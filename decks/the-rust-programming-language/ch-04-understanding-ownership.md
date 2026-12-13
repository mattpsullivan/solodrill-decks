---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 4
title: Understanding Ownership
deck: "The Rust Programming Language::Ch 04"
---

# Chapter 4: Understanding Ownership

## Pre-reading summary

### Overview

Chapter 4 introduces ownership - Rust's most distinctive feature and the mechanism by which it achieves memory safety without a garbage collector. Understanding ownership is essential because it underlies borrowing, lifetimes, and most of the compiler errors new Rustaceans encounter.

The chapter begins with context: all programs must manage memory, either through a garbage collector (Go, Java), explicit allocation/deallocation (C, C++), or Rust's ownership system - a set of compile-time rules that the compiler enforces with zero runtime cost.

**The three ownership rules:** (1) each value has exactly one owner; (2) there can only be one owner at a time; (3) when the owner goes out of scope, the value is dropped. The `drop` function is called automatically at the closing brace of the owner's scope, returning heap memory to the allocator - analogous to C++'s RAII pattern.

The chapter uses `String` (heap-allocated, growable) vs. string literals (stored in the program binary, fixed) to illustrate why ownership matters. Assigning a `String` from one variable to another performs a *move*: the first variable is invalidated and only the second is valid. This prevents double-free errors. Types that implement the `Copy` trait (integers, floats, booleans, chars, tuples of Copy types) are bitwise-copied instead, so both variables remain valid.

Passing a value to a function moves or copies it, just like assignment. Returning a value transfers ownership back to the caller. This ownership-return pattern is tedious, which motivates *references*.

**References and borrowing:** A reference (`&T`) lets you refer to a value without taking ownership of it. The action of creating a reference is called borrowing. References are immutable by default. Mutable references (`&mut T`) allow modification but come with a critical restriction: you may have *either* one mutable reference *or* any number of immutable references to a given value in a given scope - never both simultaneously. This prevents data races at compile time.

**Dangling references** are impossible in Rust: the compiler guarantees that if a reference exists, the data it points to will not go out of scope before the reference does.

**Slices** are the final topic. A slice is a reference to a contiguous subsequence of elements in a collection. String slices (`&str`) reference a portion of a `String` using range syntax (`&s[0..5]`). Because a slice holds a reference into the original data, the borrow checker catches bugs where you modify the underlying data while a slice reference is still alive. String literals are themselves `&str` slices pointing into the binary.

### Key Concepts

- Ownership rules: one owner, single owner at a time, dropped when out of scope
- Stack vs. heap - stack is fast/fixed-size; heap is dynamic but requires allocation/deallocation
- `drop` - automatically called when an owner goes out of scope (RAII)
- Move semantics - assigning a heap type invalidates the original variable
- `Clone` - explicit deep copy of heap data (`.clone()`)
- `Copy` trait - types stored entirely on the stack; assignment copies, both variables remain valid
- Types implementing `Copy`: integers, floats, `bool`, `char`, tuples of Copy types
- References (`&T`) - borrow a value without taking ownership; do not drop the value
- Borrowing rules: either one `&mut T` OR any number of `&T`, never both at once
- Dangling references are a compile-time error in Rust
- String slices (`&str`) - `&s[start..end]`; reference into a `String` or string literal
- `fn first_word(s: &str) -> &str` - idiomatic slice parameter signature

### Prerequisites

- Chapters 1–3 (variables, types, functions, basic control flow)
- No prior knowledge of memory management required, but basic familiarity with stack/heap concepts is helpful

### Learning Objectives

After reading this chapter, you will be able to:

- State the three rules of ownership and explain why each rule exists
- Distinguish between move and copy semantics and identify which types use each
- Use references to pass data to functions without transferring ownership
- Explain the borrow checker's rules for mutable and immutable references
- Explain why Rust prevents dangling references at compile time
- Create and use string slices and array slices
- Write function signatures that accept `&str` instead of `&String` for greater flexibility

## Flashcards

### What are the three rules of ownership in Rust?

1. Each value in Rust has an owner. 2. There can only be one owner at a time. 3. When the owner goes out of scope, the value will be dropped.

section:: ownership
%% id: f51eebf51a0f2690 %%

### What is the drop function in Rust and when is it called?

drop is a special function Rust calls automatically when a variable goes out of scope. It returns the memory the variable was using back to the allocator. It is called at the closing curly bracket of the owner's scope. This is analogous to RAII in C++.

section:: ownership
%% id: e604fc81ff404838 %%

### What is the difference between a String and a string literal (&str) in terms of memory?

String literal (&str): immutable, content known at compile time, stored in the program binary (static memory). String: mutable, heap-allocated, size can grow at runtime. String must be freed when done; the borrow checker handles this automatically.

section:: ownership
%% id: ca2b9b58b724c796 %%

### What is a move in Rust?

When a heap-allocated value (like String) is assigned to another variable, the original variable is invalidated and the new variable becomes the sole owner. Only the stack metadata (pointer, length, capacity) is copied - the heap data is not copied. This is called a move.

section:: ownership
%% id: 2543278abd93fb29 %%

### Why does Rust use move semantics instead of automatically deep-copying?

To avoid expensive implicit heap copies. Rust's design principle is that any automatic copying is inexpensive (stack-only). Expensive deep copies must be explicit via .clone().

section:: ownership
%% id: 85b0db7fc7c90b9b %%

### How do you perform a deep copy of a String in Rust?

let s2 = s1.clone();  This explicitly copies the heap data as well as the stack metadata. Both s1 and s2 are valid and independent.

section:: ownership
%% id: 429983e16d936fda %%

### What is the Copy trait and which types implement it?

Types with Copy are stored entirely on the stack. Assignment copies the value rather than moving it, so the original variable remains valid. Types: all integer types, all float types, bool, char, and tuples containing only Copy types.

section:: ownership
%% id: b47c44ad39e67e50 %%

### What happens to ownership when you pass a value to a function?

The same rules as assignment apply: passing a heap type moves ownership into the function (caller can no longer use it). Passing a Copy type copies it (caller can still use the original).

section:: ownership
%% id: 1e50f88088ee38c8 %%

### What is a reference in Rust and what does "borrowing" mean?

A reference (&T) is a pointer to a value that does not take ownership. Creating a reference is called borrowing. Because the reference does not own the value, the value is not dropped when the reference goes out of scope.

section:: references
%% id: 06493881cfa25c7c %%

### What are the two rules of references in Rust?

1. At any given time, you can have EITHER one mutable reference (&mut T) OR any number of immutable references (&T) - never both simultaneously. 2. References must always be valid (no dangling references).

section:: references
%% id: ba4b203b5002a5fa %%

### Why does Rust restrict you to one mutable reference at a time?

To prevent data races at compile time. A data race occurs when two or more pointers access the same data simultaneously, at least one is writing, and there is no synchronization. Rust makes this impossible by construction.

section:: references
%% id: 4f342bd6a3d67069 %%

### Can you have a mutable reference while immutable references to the same value exist?

No. You cannot create a mutable reference while any immutable references to the same value are still in use. Users of immutable references expect the value not to suddenly change. Multiple immutable references are fine because no one can modify the data.

section:: references
%% id: 4513e1e1fb6d436e %%

### What is a dangling reference and how does Rust prevent it?

A dangling reference points to memory that has been freed (the owner went out of scope). Rust prevents this at compile time: the compiler guarantees that the data a reference points to will not go out of scope before the reference itself does.

section:: references
%% id: 8c4e1503084e71b9 %%

### What is a slice in Rust?

A reference to a contiguous sequence of elements in a collection. It does not have ownership. String slices have type &str; array slices have type &[T]. Created with range syntax: &collection[start..end].

section:: slices
%% id: 53db39175b555474 %%

### How do you create a string slice?

let s = String::from("hello world"); let hello = &s[0..5]; // or &s[..5] let world = &s[6..11]; // or &s[6..]  Range indices are byte positions and must fall on valid UTF-8 character boundaries.

section:: slices
%% id: d05ecf164c18e8d3 %%

### What type do string literals have and why are they immutable?

String literals have type &str - they are string slices pointing into the program binary. Since &str is an immutable reference, string literals are immutable.

section:: slices
%% id: 94c4f14c6f7000ae %%

### Why is &str preferred over &String as a function parameter type?

fn first_word(s: &str) -> &str  Using &str accepts both string slices and references to String values (via deref coercions), making the function more general without losing any functionality.

section:: slices
%% id: 70d4f54c8fbf6838 %%

### What does Rust's borrow checker do when a slice exists and you try to modify the source?

It prevents the modification at compile time. A slice holds an immutable reference into the source. If you try to take a mutable reference (e.g., to call .clear()) while the immutable slice reference is still in use, the borrow checker rejects it.

section:: slices
%% id: 823ae8b37ddc7599 %%

### What is the difference between the length and capacity fields of a String?

Length: number of bytes currently in use. Capacity: total bytes allocated by the allocator. Capacity >= Length. The difference matters for growth behavior but not for ownership concepts.

section:: ownership
%% id: a3cc537992a2044a %%

### What is a "double free" error and how does ownership prevent it?

A double free occurs when two variables try to free the same heap memory when they go out of scope. Rust prevents it by invalidating the first variable on assignment (move semantics), so only one owner ever exists to call drop.

section:: ownership
%% id: 09fcab49bd8bd9c2 %%
