---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 13
title: Functional Language Features Iterators and Closures
deck: "The Rust Programming Language::Ch 13"
---

# Chapter 13: Functional Language Features Iterators and Closures

## Pre-reading summary

### Overview

Chapter 13 covers two powerful features inspired by functional programming: closures and iterators. Both are central to idiomatic Rust and are used throughout the standard library.

**Closures** are anonymous functions that can be stored in variables, passed as arguments, or returned from functions. Unlike regular functions, closures can capture values from the enclosing scope. Type annotations are optional because the compiler infers types from context; once the types are inferred on first use they are locked in. Closures can capture their environment in three ways - by immutable reference, by mutable reference, or by taking ownership - corresponding to the three `Fn` traits:
- `FnOnce`: can be called at least once; all closures implement this. A closure that moves a captured value out of its body implements only `FnOnce`.
- `FnMut`: can be called more than once; doesn't move captured values out but may mutate them.
- `Fn`: can be called more than once concurrently; doesn't move or mutate captured values.

The `move` keyword forces a closure to take ownership of captured values, which is necessary when passing closures to new threads.

**Iterators** provide a way to process sequences of items. They are *lazy* - they have no effect until a consuming method is called. All iterators implement the `Iterator` trait, which requires only one method: `next(&mut self) -> Option<Self::Item>`. Calling `next` consumes items one at a time, returning `Some(item)` until exhausted, then `None`.

The `Iterator` trait provides two categories of built-in methods:
- **Consuming adapters** call `next` internally and consume the iterator (e.g., `sum`, `collect`).
- **Iterator adapters** transform one iterator into another without consuming it (e.g., `map`, `filter`). They are lazy and must be chained with a consuming adapter to produce results.

The three ways to create an iterator from a collection differ in ownership: `.iter()` yields immutable references, `.into_iter()` takes ownership and yields owned values, `.iter_mut()` yields mutable references.

The chapter applies iterators to improve the Chapter 12 minigrep project: `Config::build` is updated to accept `impl Iterator<Item = String>` instead of a slice, eliminating the need for `.clone()` calls. The `search` function is rewritten as a one-liner: `contents.lines().filter(|line| line.contains(query)).collect()`.

Iterators and closures have zero overhead - Rust compiles them down to the same machine code as hand-written loops.

### Key Concepts

- Closures: anonymous functions that capture their enclosing environment
- Closure syntax: `|params| body` - type annotations optional but allowed
- Types are inferred and locked in on first use; a closure cannot be called with two different types
- Three capture modes: immutable borrow, mutable borrow, take ownership (`move`)
- `FnOnce` - callable once; `FnMut` - callable multiple times (may mutate); `Fn` - callable multiple times concurrently (no mutation)
- `move` keyword - forces closure to take ownership (needed for threads)
- Iterators are lazy: no work done until consumed
- `Iterator` trait requires implementing `fn next(&mut self) -> Option<Self::Item>`
- `.iter()` → immutable refs; `.into_iter()` → owned values; `.iter_mut()` → mutable refs
- Consuming adapters: `sum`, `collect` - consume the iterator
- Iterator adapters: `map`, `filter` - return new iterators (must be consumed to do work)
- `filter` takes a closure returning `bool`; items where closure returns true are kept
- Chaining: `.lines().filter(...).collect()` - idiomatic functional style
- `Config::build` improved to accept `impl Iterator<Item = String>` - avoids cloning
- Iterator + closure performance: zero-cost abstraction; compiles to equivalent loop code

### Prerequisites

- Chapters 1–12 (ownership, traits, generics, `Option`, `Result`, the minigrep project)
- Understanding of trait bounds and `impl Trait` syntax (Chapter 10)

### Learning Objectives

After reading this chapter, you will be able to:

- Define closures and store them in variables or pass them as arguments
- Explain when closure type annotations are required vs. optional
- Describe the three `Fn` traits and identify which a given closure implements
- Use `move` closures to transfer ownership into a thread or other context
- Explain what it means for iterators to be lazy
- Implement the `Iterator` trait by defining `next`
- Distinguish consuming adapters from iterator adapters
- Chain iterator adapters (`map`, `filter`) and consume with `collect`
- Rewrite imperative loops as iterator adapter chains
- Update a function to accept an iterator directly using `impl Iterator<Item = T>`

## Flashcards

### What is a closure in Rust and how does it differ from a function?

A closure is an anonymous function that can be stored in a variable or passed as an argument and can capture values from the enclosing scope. Unlike functions, closures don't require type annotations (types are inferred) and can reference variables defined in the surrounding context.

section:: closures
%% id: 65c3e637bb8172cd %%

### What is the syntax for a closure in Rust?

|param1, param2| expression  or with a block body:  |param1, param2| { statement; expression }  Pipe characters (|) delimit the parameter list. Type annotations are optional: |x: u32| -> u32 { x + 1 }.

section:: closures
%% id: c9ce09a59ecae366 %%

### Once a closure's types are inferred, can they change?

No. On first call, the compiler infers and locks in the concrete types for the closure's parameters and return value. Calling the same closure with a different type causes a compile error.

section:: closures
%% id: 662eef359c83d8b0 %%

### What are the three Fn traits and what do they represent?

FnOnce - the closure can be called at least once; all closures implement this. FnMut - the closure can be called more than once and may mutate captured values. Fn - the closure can be called more than once concurrently without mutating captured values.

section:: closures
%% id: 0de19b0fbf681ac4 %%

### Which Fn trait does a closure that moves a captured value out of its body implement?

Only FnOnce. Because it moves the value out, the closure cannot be called a second time (the value is gone). It cannot implement FnMut or Fn.

section:: closures
%% id: 97741b1c87a0fbfd %%

### What does the move keyword do on a closure?

Forces the closure to take ownership of all values it captures from the environment, even if the closure body only needs a reference. Commonly used when passing a closure to a new thread so the closure owns its data independently of the spawning thread.

section:: closures
%% id: a481cf122a5f6cd7 %%

### How does a closure decide whether to borrow immutably, borrow mutably, or take ownership of a captured value?

Rust automatically chooses the least restrictive capture mode required by the closure body. If the body only reads the value, it borrows immutably. If it mutates, it borrows mutably. If it moves the value out (e.g., returns it or moves it into a function), it takes ownership. The move keyword overrides this to always take ownership.

section:: closures
%% id: e8ab28798515172e %%

### What is the Iterator trait and what is the only required method?

pub trait Iterator { type Item; fn next(&mut self) -> Option<Self::Item>; }  Only next must be implemented. It returns Some(item) for each element and None when iteration is exhausted. All other Iterator methods have default implementations built on next.

section:: iterators
%% id: acc7292f1f01159d %%

### What does it mean that iterators in Rust are lazy?

Iterators do nothing until a consuming method is called. Creating an iterator or chaining adapter methods (map, filter) allocates no computation. Work only happens when a consuming adapter (collect, sum, for loop, etc.) drives the iterator by calling next.

section:: iterators
%% id: 74ae0a2ce66dae32 %%

### What is the difference between .iter(), .into_iter(), and .iter_mut()?

.iter() - yields immutable references (&T) to elements; collection is not consumed. .into_iter() - takes ownership of the collection and yields owned values (T). .iter_mut() - yields mutable references (&mut T); collection must be mutable.

section:: iterators
%% id: a21757f974dd83a1 %%

### What is a consuming adapter?

An Iterator method that calls next internally and thereby consumes the iterator. Examples: sum (adds all values, takes ownership of iterator), collect (gathers items into a collection). After calling a consuming adapter you can no longer use the iterator.

section:: iterators
%% id: 3f0f5c775d4ad32f %%

### What is an iterator adapter?

An Iterator method that returns a new iterator by transforming the original, without consuming it. Examples: map (applies a closure to each item), filter (keeps items where closure returns true). Iterator adapters are lazy - they must be chained with a consuming adapter to produce results.

section:: iterators
%% id: e000834ff09a21a9 %%

### How does map work and why do you need to call collect after it?

map(|item| transform(item)) returns a new lazy iterator that applies the closure to each element. Because iterators are lazy, calling map alone does nothing. You must call a consuming adapter like collect() to actually drive the iteration and gather results.

section:: iterators
%% id: 812d0b812513e26e %%

### How does filter work with closures?

filter(|item| predicate(item)) returns a new iterator that only yields items for which the closure returns true. The closure receives a reference to each item. Like all iterator adapters, filter is lazy and must be consumed.

section:: iterators
%% id: b34f008fe9ef9fb8 %%

### How can you use filter with a closure that captures an environment variable?

fn shoes_in_size(shoes: Vec<Shoe>, shoe_size: u32) -> Vec<Shoe> { shoes.into_iter().filter(|s| s.size == shoe_size).collect() }  The closure captures shoe_size from the enclosing function's scope. into_iter takes ownership of shoes so owned Shoe values are yielded.

section:: iterators
%% id: 43cf3ca6e0943dc6 %%

### How was Config::build improved using iterators in Chapter 13?

The signature changed from fn build(args: &[String]) to fn build(mut args: impl Iterator<Item = String>). The body calls args.next() to skip the program name, then next() again for query and file_path, matching on Some/None instead of indexing. This eliminates the need for .clone() calls.

section:: improving-io-project
%% id: dffcfca4739d9a9e %%

### How was the search function improved using iterator adapters?

The imperative version used a mutable results Vec and a for loop. The iterator version is: contents.lines().filter(|line| line.contains(query)).collect()  One expression, no mutable state, same behavior and performance.

section:: improving-io-project
%% id: d629e4844463d679 %%

### What is the performance of iterators and closures in Rust compared to hand-written loops?

Equivalent - zero-cost abstraction. The compiler compiles iterator chains and closures into the same (or better) machine code as equivalent imperative loops. There is no runtime overhead for using the higher-level functional style.

section:: iterators
%% id: d55a55459725d04d %%

### How do you implement the Iterator trait for a custom type?

Define the associated type Item and implement fn next(&mut self) -> Option<Self::Item>. Mutate self to advance internal state, return Some(value) for each item, and return None when done. All other iterator methods (map, filter, sum, etc.) are then available for free.

section:: iterators
%% id: 6b44205e68706202 %%

### Why can a closure passed to sort_by_key not implement only FnOnce?

sort_by_key calls the closure once per element during sorting, so it must be callable multiple times - it needs FnMut or Fn. A closure that moves a captured value out of its body is FnOnce and therefore cannot be used with sort_by_key. To count sort operations, capture a mutable counter reference (FnMut) instead of moving a value out.

section:: closures
%% id: be8fdabdb8316733 %%
