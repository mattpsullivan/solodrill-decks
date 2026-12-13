---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 15
title: Smart Pointers
deck: "The Rust Programming Language::Ch 15"
---

# Chapter 15: Smart Pointers

## Pre-reading summary

### Overview

Chapter 15 covers smart pointers - data structures that act like pointers but carry additional metadata and capabilities. While references only borrow data, smart pointers often own the data they point to. Smart pointers implement the `Deref` trait (enabling use with the `*` operator) and the `Drop` trait (enabling custom cleanup logic). The chapter covers four primary smart pointers and two supporting concepts.

**`Box<T>`** allocates data on the heap with no runtime overhead beyond the allocation itself. The stack holds a fixed-size pointer; the heap holds the data. Three key use cases: (1) storing a type whose size is unknown at compile time (recursive types), (2) transferring ownership of large data without copying it, (3) owning a value as a trait object. The canonical example is enabling recursive types by using `Box<List>` inside a cons list `enum` - `Box<T>` has a known, fixed pointer size, breaking the infinite size recursion.

**`Deref` trait** customizes the `*` dereference operator. Implementing `fn deref(&self) -> &Self::Target` allows your type to be treated like a reference. Rust also performs *deref coercion* automatically when passing arguments to functions: a chain of `deref` calls converts the provided type to the needed type at compile time with no runtime penalty. For example, `&Box<String>` coerces to `&String` coerces to `&str`. Mutable deref coercion uses the `DerefMut` trait; `&mut T` can coerce to `&mut U` or `&U`, but `&T` cannot coerce to `&mut U`.

**`Drop` trait** customizes what happens when a value goes out of scope. Implement `fn drop(&mut self)` to run arbitrary cleanup code (close files, free memory, release locks). `Drop` is in the prelude; Rust calls it automatically in reverse order of creation. You cannot call `.drop()` explicitly - instead use `std::mem::drop(value)` to force early cleanup.

**`Rc<T>`** (reference counting) enables multiple owners of the same heap data in single-threaded code. `Rc::clone(&a)` increments the reference count cheaply (no deep copy). `Rc::strong_count(&a)` returns the current count. When the count reaches 0 the data is cleaned up. `Rc<T>` only allows immutable access - it cannot be used to share mutable data.

**`RefCell<T>`** implements *interior mutability*: it enforces the borrowing rules at runtime rather than compile time. If you violate the rules (e.g., two mutable borrows in the same scope), the program panics. Use `.borrow()` to get an immutable `Ref<T>` and `.borrow_mut()` to get a mutable `RefMut<T>`. `Rc<RefCell<T>>` is the standard combination for data with multiple owners that also needs mutability.

**Reference cycles** can occur when `Rc<T>` and `RefCell<T>` are combined: items that point to each other will have counts that never reach 0, leaking memory. Prevent cycles by using `Weak<T>` for non-owning references. `Rc::downgrade(&rc)` creates a `Weak<T>` that increments `weak_count` but not `strong_count`. To access the data through a `Weak<T>`, call `.upgrade()` which returns `Option<Rc<T>>` - `None` if the value has been dropped. Use `Rc<T>` for ownership relationships and `Weak<T>` for back-references (e.g., child→parent in a tree).

### Key Concepts

- Smart pointers implement `Deref` and `Drop`; they usually own their data
- `Box<T>` - heap allocation, no overhead, enables recursive types and trait objects
- Recursive type fix: `Cons(i32, Box<List>)` instead of `Cons(i32, List)`
- `Deref` trait: `fn deref(&self) -> &Self::Target` - enables `*` operator on custom types
- Deref coercion: automatic chained `deref` calls at call sites; zero runtime cost
- `DerefMut` for mutable deref coercion; `&mut T` → `&mut U` or `&T` → `&U` but not `&T` → `&mut U`
- `Drop` trait: `fn drop(&mut self)` - custom cleanup; called automatically in reverse creation order
- Cannot call `.drop()` explicitly; use `std::mem::drop(value)` for early cleanup
- `Rc<T>` - reference counting for multiple owners; single-threaded only; immutable access
- `Rc::clone(&a)` - increments count (cheap); `Rc::strong_count(&a)` - inspect count
- `RefCell<T>` - interior mutability; borrowing rules enforced at runtime; panics on violation
- `.borrow()` → `Ref<T>`; `.borrow_mut()` → `RefMut<T>`
- `Rc<RefCell<T>>` - multiple owners with interior mutability
- Reference cycles with `Rc<T>` + `RefCell<T>` can leak memory
- `Weak<T>` - non-owning reference; `Rc::downgrade` creates it; `.upgrade()` → `Option<Rc<T>>`
- Use `Rc<T>` for ownership, `Weak<T>` for non-owning back-references (e.g., parent pointers)

### Prerequisites

- Chapters 1–14 (ownership, references, structs, enums, traits, generics)
- Chapter 4's borrow checker rules (one mutable or many immutable references)

### Learning Objectives

After reading this chapter, you will be able to:

- Explain what smart pointers are and how they differ from references
- Use `Box<T>` to allocate heap data and enable recursive types
- Implement the `Deref` trait to enable `*` dereference on a custom type
- Explain deref coercion and why it has no runtime cost
- Implement the `Drop` trait for custom cleanup; use `std::mem::drop` for early drops
- Use `Rc<T>` to share ownership of data between multiple parts of a program
- Explain what interior mutability is and when to use `RefCell<T>`
- Combine `Rc<T>` and `RefCell<T>` for shared mutable data
- Identify reference cycles and explain why they cause memory leaks
- Use `Weak<T>` to break reference cycles, with `.upgrade()` to safely access the value

## Flashcards

### What is a smart pointer in Rust and how does it differ from a reference?

A smart pointer is a data structure that acts like a pointer but also has additional metadata and capabilities. Unlike references (which only borrow data), smart pointers usually own the data they point to. Smart pointers implement the Deref and Drop traits.

section:: smart-pointers
%% id: 628f1e0bab367c4e %%

### What are the three main use cases for Box<T>?

1. Storing a type whose size is unknown at compile time (e.g., recursive types). 2. Transferring ownership of large data without copying it on the stack. 3. Owning a value that implements a particular trait (trait objects).

section:: box
%% id: f49ddfce47f52b9f %%

### How does Box<T> solve the recursive type problem?

A recursive enum like Cons(i32, List) has infinite size because Rust can't compute it. Wrapping the recursive part in a Box gives it a fixed, pointer-sized slot: Cons(i32, Box<List>). Box<T> always has a known size (a pointer), breaking the infinite chain.

section:: box
%% id: 320195b0b9e3fecd %%

### What does the Deref trait do and what method must you implement?

The Deref trait customizes the behavior of the * dereference operator. You must implement fn deref(&self) -> &Self::Target, which returns a reference to the inner data. Rust then calls this method when * is used on the type.

section:: deref
%% id: b2a53206d74786e1 %%

### What is deref coercion and when does Rust apply it?

Deref coercion is an automatic conversion Rust applies when passing a reference to a function or method: it repeatedly calls deref() to convert the argument type into the parameter type. For example, &Box<String> → &String → &str. It happens at compile time with no runtime cost.

section:: deref
%% id: c65d2cf35fd09948 %%

### What are the three deref coercion cases Rust supports?

1. &T → &U when T: Deref<Target=U> (immutable to immutable). 2. &mut T → &mut U when T: DerefMut<Target=U> (mutable to mutable). 3. &mut T → &U when T: Deref<Target=U> (mutable to immutable). The reverse (immutable to mutable) is never allowed.

section:: deref
%% id: a2f03f102e2cf2f8 %%

### What does the Drop trait do and what method must you implement?

The Drop trait specifies code to run when a value goes out of scope. Implement fn drop(&mut self) with your cleanup logic (free resources, close files, etc.). Rust calls drop automatically at the end of scope in reverse order of creation. Drop is included in the prelude.

section:: drop
%% id: 90d199e64d87e0b4 %%

### Why can't you call .drop() explicitly and what should you use instead?

Rust disallows calling the Drop trait's drop method directly because Rust would still call it automatically at end of scope, causing a double-free. To force early cleanup, call std::mem::drop(value), which is a different function in the prelude that accepts the value and drops it.

section:: drop
%% id: 801d40875b8caf55 %%

### What is Rc<T> and when should you use it?

Rc<T> is a reference-counted smart pointer for single-threaded code that enables multiple ownership of the same heap data. Use it when you can't determine at compile time which part of your program will finish using the data last. Rc<T> allows only immutable access.

section:: rc
%% id: c80183bb70385922 %%

### How do you create additional owners with Rc<T>?

Call Rc::clone(&a) to create a new owner. This increments the strong reference count by 1 (cheaply - it doesn't deep-copy the data). Each clone points to the same allocation. When the strong count reaches 0, the data is cleaned up.

section:: rc
%% id: d2b2f313e972bf6d %%

### What is the interior mutability pattern and which type implements it?

Interior mutability allows mutation of data even when there are immutable references to it, by deferring borrow checking to runtime. RefCell<T> is the standard library type that implements this pattern. It enforces the same borrow rules as the compiler but panics at runtime instead of giving a compile error.

section:: refcell
%% id: 8799178d3e8ae828 %%

### How do you borrow from a RefCell<T>?

Call .borrow() to get an immutable Ref<T> smart pointer, or .borrow_mut() to get a mutable RefMut<T> smart pointer. RefCell<T> tracks how many borrows are active: any number of immutable borrows OR one mutable borrow at a time. Violating this panics at runtime with "already borrowed".

section:: refcell
%% id: 7576401a1ab395b6 %%

### What is the typical use case for combining Rc<T> and RefCell<T>?

Rc<RefCell<T>> gives you data with multiple owners that can also be mutated. Rc<T> provides multiple ownership; RefCell<T> provides interior mutability so you can call .borrow_mut() even through immutable Rc references. This is a common pattern for shared mutable data in single-threaded code.

section:: refcell
%% id: ef972b90267594c4 %%

### What is a reference cycle and why is it a problem?

A reference cycle occurs when Rc<T> values point to each other in a cycle. Each item's reference count never reaches 0 because every item is still referenced by another item in the cycle. The values are never dropped, leaking memory for the lifetime of the program.

section:: weak
%% id: febac854f9cbe8bd %%

### What is Weak<T> and how does it prevent reference cycles?

Weak<T> is a non-owning reference to Rc<T> data. Created via Rc::downgrade(&rc), it increments weak_count but not strong_count. The Rc<T> is dropped when strong_count reaches 0, regardless of weak_count. Weak references represent non-ownership relationships (e.g., child→parent), breaking cycles.

section:: weak
%% id: bcab611fbb9d1362 %%

### How do you access the value behind a Weak<T>?

Call .upgrade() on the Weak<T>, which returns Option<Rc<T>>. Returns Some(rc) if the Rc<T> has not yet been dropped, or None if it has. This forces you to handle the case where the value may no longer exist, preventing dangling references.

section:: weak
%% id: 4f68d6401a8c8699 %%

### When should a reference be Rc<T> vs Weak<T> in a tree structure?

Use Rc<T> for ownership relationships: a parent should own its children (if the parent is dropped, children are dropped too). Use Weak<T> for non-ownership back-references: a child should not own its parent (dropping a child should not drop the parent). Parent has children: Vec<Rc<Node>>. Child has parent: RefCell<Weak<Node>>.

section:: weak
%% id: 52cf09e70cbfec14 %%

### What is the difference between Box<T>, Rc<T>, and RefCell<T> regarding ownership and borrow checking?

Box<T> - single owner; borrowing checked at compile time (immutable or mutable). Rc<T> - multiple owners; only immutable borrows; checked at compile time. RefCell<T> - single owner; immutable or mutable borrows; checked at runtime (panics on violation).

section:: smart-pointers
%% id: a0c57db7d231a836 %%

### How does Rc::clone differ from calling .clone() on normal types?

Rc::clone(&a) only increments the reference count - it does not make a deep copy of the data. Calling .clone() on most types performs a full data copy. By convention, Rc::clone is used for reference counting to visually distinguish it from expensive deep copies when reviewing code for performance.

section:: rc
%% id: bac58d8225770d91 %%

### What happens when you call *y on a Box<T> value (e.g., let y = Box::new(5))?

Rust calls y.deref() under the hood, which returns a reference to the inner value, then dereferences that reference. The result is the same as dereferencing a plain reference. The * operator on Box<T> works because Box<T> implements the Deref trait.

section:: deref
%% id: 3dad0290cb41e3e4 %%
