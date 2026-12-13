---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 20
title: Advanced Features
deck: "The Rust Programming Language::Ch 20"
---

# Chapter 20: Advanced Features

## Pre-reading summary

### Overview

Chapter 20 is a reference chapter covering advanced Rust features you will encounter occasionally but not use every day. It spans five major topics: unsafe Rust, advanced traits, advanced types, advanced functions and closures, and macros.

**Unsafe Rust:** The `unsafe` keyword unlocks five capabilities unavailable in safe Rust - the "unsafe superpowers": dereferencing raw pointers (`*const T` / `*mut T`), calling unsafe functions, accessing or modifying mutable static variables, implementing unsafe traits, and accessing union fields. Raw pointers can be created in safe code but can only be dereferenced inside an `unsafe` block. Unsafe does not disable the borrow checker - references are still checked. The best practice is to wrap unsafe code in a safe abstraction with a well-documented public API. The Miri tool runs programs dynamically to detect undefined behavior in unsafe code. Use SAFETY comments to document why unsafe operations are valid.

**Advanced traits - associated types:** An associated type (`type Item;` in a trait) is a type placeholder that implementors specify exactly once. Contrast with generics: if `Iterator` used `Iterator<T>`, a type could implement it multiple times with different `T`s; with `type Item` it can only be implemented once, eliminating annotation noise at call sites.

**Advanced traits - operator overloading and default type parameters:** Operators correspond to traits in `std::ops`. Implement `Add` to overload `+`. The `Add` trait has a default type parameter `Rhs=Self`; override it (`impl Add<Meters> for Millimeters`) to add different types together.

**Advanced traits - fully qualified syntax:** When multiple traits define methods with the same name, use `TraitName::method(&value)` or `<Type as Trait>::function(...)` (fully qualified syntax) to disambiguate. The latter form is required for associated functions (no `self` parameter).

**Advanced traits - supertraits and newtype pattern:** A supertrait is a dependency between traits: `trait OutlinePrint: fmt::Display` requires `Display` to be implemented before `OutlinePrint` can be implemented. The newtype pattern (a single-field tuple struct wrapping another type) lets you implement external traits on external types, working around the orphan rule. There is zero runtime overhead.

**Advanced types:** The newtype pattern also enforces units of measure at the type level and hides implementation details. Type aliases (`type Kilometers = i32;`) create synonyms - values are interchangeable with the aliased type, providing no type-safety benefit but reducing repetition (common with `Result<T, std::io::Error>`). The never type `!` (the empty type) is the return type of diverging functions - functions that never return. Expressions of type `!` can be coerced to any type, which is why `continue`, `panic!`, and infinite `loop` are valid in match arms expecting a specific type. Dynamically sized types (DSTs / unsized types) like `str` and trait objects can only be used behind a pointer. The `Sized` trait is automatically implemented for all compile-time-sized types; generic functions implicitly add `T: Sized`. Use `?Sized` to relax this: `fn foo<T: ?Sized>(t: &T)`.

**Advanced functions and closures:** Functions coerce to the function pointer type `fn` (lowercase). `fn` is a type, not a trait; it implements all three closure traits (`Fn`, `FnMut`, `FnOnce`). Pass function pointers where closures are expected. Enum variant initializers also act as function pointers. To return a closure from a function, use `impl Fn(...)` syntax for a single closure type or `Box<dyn Fn(...)>` when returning closures of different concrete types.

**Macros:** Macros are metaprogramming - code that writes code. Two categories: (1) declarative macros (`macro_rules!`) - pattern-match Rust token trees and substitute code; defined with `#[macro_export]`; (2) procedural macros - accept a `TokenStream` and produce a `TokenStream`. Three kinds of procedural macros: custom derive (`#[derive(MyTrait)]`, defined with `#[proc_macro_derive]`), attribute-like (custom attributes applicable to any item, `#[proc_macro_attribute]`), and function-like (look like function calls, `#[proc_macro]`). Procedural macro crates must have `proc-macro = true` in Cargo.toml; use the `syn` crate to parse Rust code and `quote!` to generate it.

### Key Concepts

- `unsafe { }` block - grants five superpowers; borrow checker still applies inside
- Raw pointers: `*const T`, `*mut T` - created safely, dereferenced only in `unsafe`
- `unsafe fn` - caller must uphold documented invariants; call only inside `unsafe` block
- Safe abstraction - wraps unsafe code; public API is safe; common pattern in std library
- Miri - dynamic tool detecting undefined behavior in unsafe code (`cargo +nightly miri run`)
- `unsafe trait` / `unsafe impl` - declare and implement traits with compiler-unverifiable invariants
- Mutable `static` - global variable; reading/writing is `unsafe`; prefer concurrency primitives
- Associated type (`type Item`) - one implementation per type; cleaner than generic parameters
- Operator overloading via `std::ops` traits (e.g., `impl Add for Point`)
- Default type parameters: `trait Add<Rhs=Self>` - use `impl Add<OtherType>` to override
- Fully qualified syntax: `<Type as Trait>::function(...)` - disambiguate same-named methods
- Supertraits: `trait Foo: Bar` - implementing `Foo` requires `Bar`
- Newtype pattern - single-field tuple struct; bypasses orphan rule; zero runtime cost
- Type alias: `type Thunk = Box<dyn Fn() + Send + 'static>` - synonym, no type safety
- Never type `!` - return type of diverging functions; coerces to any type
- DSTs (unsized types) - must be behind a pointer; `?Sized` bound relaxes `Sized` requirement
- `fn` type (function pointer) - implements all `Fn` traits; use when C FFI required
- Return closure: `impl Fn(i32) -> i32` (single type) or `Box<dyn Fn(i32) -> i32>` (multiple)
- `macro_rules!` - declarative macro; pattern-matched token tree substitution
- Procedural macros: custom derive, attribute-like, function-like - all transform `TokenStream`
- `syn` crate - parse Rust code; `quote!` macro - generate Rust code

### Prerequisites

- All previous chapters (this is the final advanced-topics chapter before the capstone project)
- Chapter 10 (traits, generics)
- Chapter 15 (smart pointers, `Box<T>`, `Rc<T>`)
- Chapter 16 (`Send`/`Sync`)
- Chapter 19 (patterns)

### Learning Objectives

After reading this chapter, you will be able to:

- List the five unsafe superpowers and explain when each is appropriate
- Dereference raw pointers and write a safe abstraction over unsafe code
- Use `extern "C"` blocks to call C functions (FFI) and expose Rust functions to C
- Explain associated types and why they are preferable to generic parameters in many trait definitions
- Overload operators by implementing `std::ops` traits
- Use fully qualified syntax to disambiguate identical method names from multiple traits
- Define supertraits to express trait dependencies
- Use the newtype pattern to implement external traits on external types
- Create type aliases to reduce repetition in complex type signatures
- Explain the never type `!` and why `continue`, `panic!`, and infinite loops have type `!`
- Explain dynamically sized types and the `Sized` / `?Sized` distinction
- Pass and return function pointers using the `fn` type
- Return closures from functions using `impl Fn` or `Box<dyn Fn>`
- Distinguish declarative (`macro_rules!`) from procedural macros and name the three kinds of procedural macros
- Read a `macro_rules!` definition and understand its pattern-matching structure

## Flashcards

### What are the five unsafe superpowers in Rust?

1. Dereference a raw pointer. 2. Call an unsafe function or method. 3. Access or modify a mutable static variable. 4. Implement an unsafe trait. 5. Access fields of a union. These are the only things the unsafe keyword unlocks - the borrow checker and all other safety checks still apply inside unsafe blocks.

section:: unsafe
%% id: 9834168021c30b66 %%

### What is a raw pointer and how does it differ from a reference?

Raw pointers (*const T and *mut T) are similar to references but: they can ignore borrowing rules (both mutable and immutable pointers to the same location are allowed), they aren't guaranteed to point to valid memory, they can be null, and they don't implement automatic cleanup. You can create them in safe code but can only dereference them inside an unsafe block.

section:: unsafe
%% id: 365acff429957dd5 %%

### How do you create raw pointers in Rust?

Using raw borrow operators: let r1 = &num as *const i32 creates an immutable raw pointer; let r2 = &mut num as *mut i32 creates a mutable raw pointer. You can also cast an integer address: let r = 0x012345usize as *const i32. Creating raw pointers is safe; dereferencing them requires an unsafe block.

section:: unsafe
%% id: c34e59b33efe7b1e %%

### What is a safe abstraction over unsafe code?

A function that contains unsafe code internally but presents a safe public API. The function author verifies that the unsafe operations are valid given the function's contracts, so callers don't need to use unsafe. Example: std's slice::split_at_mut uses unsafe raw pointers internally but is callable from safe Rust. This is the standard pattern for std library code.

section:: unsafe
%% id: 0e1f9bfa47b8fb2f %%

### What is the extern keyword used for and why are extern functions unsafe?

extern "C" { fn abs(input: i32) -> i32; } declares a Foreign Function Interface (FFI) to call functions from another language. Functions declared inside extern blocks are unsafe to call because Rust can't verify the other language's memory safety guarantees. To expose a Rust function to C, use #[unsafe(no_mangle)] pub extern "C" fn call_from_c() { ... }.

section:: unsafe
%% id: ab9a53f396e580a8 %%

### What is a mutable static variable and why is accessing it unsafe?

Static variables (static mut COUNTER: u32 = 0;) are global variables with a 'static lifetime. Reading or writing a mutable static variable is unsafe because multiple threads accessing the same mutable global can cause data races - the compiler cannot prevent this. Prefer concurrency primitives (Arc<Mutex<T>>) instead where possible.

section:: unsafe
%% id: 2071758337488620 %%

### What is Miri and how do you use it?

Miri is an official Rust tool that dynamically checks programs for undefined behavior at runtime. It catches memory safety violations in unsafe code that the borrow checker cannot detect statically. Install with rustup +nightly component add miri and run with cargo +nightly miri run or cargo +nightly miri test. If Miri catches a problem you know there is a bug; if it doesn't catch one there may still be a bug.

section:: unsafe
%% id: 4e9885f70d2c9fdb %%

### What is an associated type in a trait and why use it instead of a generic parameter?

An associated type (type Item; in a trait) is a type placeholder the implementor specifies once. With generics, a type could implement the trait multiple times with different type parameters, requiring type annotations at every call site. With an associated type, there can be only one implementation per type, so the compiler can infer the type without annotation. Example: Iterator uses type Item rather than Iterator<T>.

section:: advanced-traits
%% id: 57ce9bd7fe97f91e %%

### How do you overload an operator in Rust?

Implement the corresponding trait from std::ops. For example, to overload + for a Point type, implement Add for Point. The Add trait has an associated type Output (the return type) and a default type parameter Rhs=Self (the type of the right-hand operand). To add two different types, specify impl Add<OtherType> for MyType.

section:: advanced-traits
%% id: ed2f50d2b7fea41e %%

### What is fully qualified syntax and when is it required?

Fully qualified syntax is <Type as Trait>::function(receiver, ...) and is used to disambiguate when multiple traits define methods with the same name. For methods (with self), Trait::method(&value) often suffices because Rust can use self's type. For associated functions (no self), fully qualified syntax is required: <Dog as Animal>::baby_name().

section:: advanced-traits
%% id: beb2824cb2ee7be0 %%

### What is a supertrait?

A supertrait is a trait that another trait depends on. Declaring trait OutlinePrint: fmt::Display means any type implementing OutlinePrint must also implement fmt::Display. Inside OutlinePrint's methods you can call Display methods (like to_string()) because the bound guarantees they exist. If you try to implement OutlinePrint on a type that doesn't implement Display, the compiler reports an error.

section:: advanced-traits
%% id: bc763329c38f1353 %%

### What is the newtype pattern and what two problems does it solve?

The newtype pattern wraps an existing type in a single-field tuple struct: struct Wrapper(Vec<String>). It solves two problems: (1) the orphan rule - you can implement external traits on external types by wrapping the external type in a local newtype; (2) type-level distinctions - Millimeters(u32) and Meters(u32) are distinct types preventing accidental mixing. There is zero runtime overhead; the wrapper is elided at compile time.

section:: advanced-types
%% id: 02b501b3f762e7ec %%

### What is a type alias and how does it differ from the newtype pattern?

A type alias (type Kilometers = i32;) gives an existing type a new name. Unlike newtypes, aliases create no new type - Kilometers and i32 are interchangeable and the compiler does not distinguish them, so no type-safety benefit is gained. Aliases are useful for reducing repetition of long types, such as type Result<T> = std::result::Result<T, std::io::Error>; in std::io.

section:: advanced-types
%% id: 1214205340a3eb33 %%

### What is the never type ! and what can it be coerced into?

The never type ! is the empty type - it has no values. Functions that return ! are called diverging functions; they never return (they loop forever, panic, or call process::exit). An expression of type ! can be coerced into any other type. This is why continue (type !), panic! (type !), and infinite loops (type !) are valid in match arms where the other arms return a concrete type.

section:: advanced-types
%% id: f236c2f307bef5c1 %%

### What are dynamically sized types (DSTs) and what rule governs their use?

DSTs (also called unsized types) are types whose size can only be known at runtime, such as str and trait objects (dyn Trait). Because Rust must know a type's size to allocate memory for it, you can never have a DST value directly. The golden rule: DSTs must always be placed behind some kind of pointer - &str, Box<str>, &dyn Trait, Box<dyn Trait>, etc. The pointer stores both the data address and the size metadata.

section:: advanced-types
%% id: 611eda9abe2b80ce %%

### What is the Sized trait and how do you opt out of it?

Sized is a marker trait automatically implemented for every type whose size is known at compile time. Rust implicitly adds T: Sized to every generic function. To accept DSTs, use the special ?Sized bound: fn foo<T: ?Sized>(t: &T) - this means "T may or may not be Sized." Because T might not be Sized, you must use it behind a reference (&T or Box<T>). ?Sized is the only trait that can be used with this "maybe" syntax.

section:: advanced-types
%% id: b7572f6567c61132 %%

### What is the fn type (function pointer) and how does it differ from the Fn closure trait?

fn (lowercase) is a type, not a trait. A variable of type fn(i32) -> i32 holds a pointer to a function. Function pointers implement all three closure traits (Fn, FnMut, FnOnce), so you can always pass a function pointer where a closure is expected. Unlike closures, fn is a concrete type rather than a trait bound, which is required when interfacing with C (C has functions but not closures). Enum variant constructors also act as function pointers.

section:: functions-closures
%% id: 5833dc61602bd29e %%

### How do you return a closure from a function, and when must you use a trait object?

To return a single concrete closure type, use impl Fn syntax: fn returns_closure() -> impl Fn(i32) -> i32 { |x| x + 1 }. When you need to return closures of different concrete types from the same function (e.g., collected in a Vec), use a trait object: fn returns_closure() -> Box<dyn Fn(i32) -> i32> { Box::new(|x| x + 1) }. Each impl Fn use produces a distinct opaque type, so you can't mix them without a trait object.

section:: functions-closures
%% id: f325009eca85e38c %%

### What is a declarative macro (macro_rules!) and how does it work?

A declarative macro uses macro_rules! to define pattern-matching rules over Rust token trees. When called, the macro compares its input tokens against each pattern; the code block associated with the first matching pattern is substituted for the macro call at compile time. Patterns use $variable:fragment_specifier syntax (e.g., $x:expr). Mark a macro with #[macro_export] to make it available when the crate is imported.

section:: macros
%% id: 4cd420c08e7e0c1c %%

### What are the three kinds of procedural macros and how do they differ?

Custom derive macros (#[derive(MyTrait)]) generate trait implementations for annotated structs/enums. Attribute-like macros (#[route(GET, "/")]) create new custom attributes usable on any item including functions. Function-like macros (sql!(SELECT ...)) look like function calls but operate on arbitrary token streams. Derive macros and function-like macros take one TokenStream as input. Attribute-like macros take two: the attribute's arguments and the annotated item. All three return a TokenStream. They must live in their own crate with proc-macro = true in Cargo.toml.

section:: macros
%% id: 0f49bcf0e72ccadc %%
