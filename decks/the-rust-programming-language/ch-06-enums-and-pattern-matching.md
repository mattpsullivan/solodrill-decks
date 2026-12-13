---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 6
title: Enums and Pattern Matching
deck: "The Rust Programming Language::Ch 06"
---

# Chapter 6: Enums and Pattern Matching

## Pre-reading summary

### Overview

Chapter 6 introduces enums, Rust's tool for defining a type that can be one of several distinct variants. Enums in Rust are far more powerful than in many other languages: each variant can carry different data, making enums a kind of algebraic data type. The chapter then covers the `match` control flow construct and the `if let` / `let...else` shorthand, which are the idiomatic ways to work with enums.

An enum is defined with `enum TypeName { Variant1, Variant2, ... }`. Variants can hold no data, tuple-style data, or named struct-style data - and different variants within the same enum can have completely different shapes. You can also define `impl` blocks on enums to attach methods, just like structs.

The most important enum in Rust is `Option<T>`, defined in the standard library. It replaces null: instead of a value possibly being absent (and crashing at runtime when you access it), Rust forces you to handle both `Some(value)` and `None` explicitly. Because Rust has no null, you can never accidentally use an `Option<T>` as if it were a plain `T` - the type system requires you to extract the inner value first.

The `match` expression is Rust's pattern matching construct. It compares a value against a sequence of patterns and runs the code for the first match. Patterns can bind to the data inside enum variants, giving you access to the contained value. `match` is exhaustive: the compiler rejects code that does not handle all possible variants. Catch-all patterns (`other` to use the value, `_` to discard it) can handle remaining cases.

For situations where you only care about one variant, `if let` provides a more concise alternative to `match`. `let...else` extends this pattern: it lets you extract a value from a pattern and return early (break, continue, or return) if the pattern does not match, keeping the happy path un-nested.

### Key Concepts

- `enum` definition with variants (no data, tuple data, named struct data)
- Each variant can carry a different type and amount of data
- `impl` blocks on enums work the same as on structs
- `Option<T>` - `Some(T)` or `None`; Rust's replacement for null
- You cannot use `Option<T>` as `T` directly - must unwrap or match
- `match` - exhaustive pattern matching; runs code for the first matching arm
- Patterns in match arms can bind to the data inside variants
- Exhaustiveness: the compiler requires all variants to be covered
- Catch-all patterns: `other` (binds the value) or `_` (discards it)
- `if let` - concise single-variant match; optionally paired with `else`
- `let...else` - extract a pattern or run an else block that diverges (return/break/continue)

### Prerequisites

- Chapters 1–5 (variables, functions, control flow, ownership, structs)
- Familiarity with the concept of sum types is helpful but not required

### Learning Objectives

After reading this chapter, you will be able to:

- Define enums with variants that carry no data, tuple data, or struct data
- Explain why `Option<T>` is safer than null and how to work with it
- Write `match` expressions that handle all variants of an enum
- Bind to data inside enum variants using patterns in `match` arms
- Use catch-all patterns (`other` and `_`) to handle remaining cases
- Use `if let` as a concise alternative to single-arm `match`
- Use `let...else` to extract values from patterns and diverge on mismatch

## Flashcards

### How do you define an enum in Rust?

Use the enum keyword followed by a name and a block of variant names. Example: enum Direction { North, South, East, West }

section:: enums
%% id: 1afc23aa8d00dc4e %%

### Can enum variants in Rust carry data?

Yes. Variants can hold no data, unnamed tuple data, or named struct data, and different variants in the same enum can have different shapes. Example: enum Message { Quit, Move { x: i32, y: i32 }, Write(String), ChangeColor(i32, i32, i32) }

section:: enums
%% id: 153f7297ab8428f4 %%

### What is the advantage of putting data directly in an enum variant instead of using a struct?

Each variant becomes a constructor function automatically, and a single enum type can represent all variants. You don't need a separate wrapper struct or trait to group them - the enum itself is the type.

section:: enums
%% id: 623ef0ac13d80ae9 %%

### Can you define methods on an enum in Rust?

Yes. impl blocks work the same on enums as on structs. Example: impl Message { fn call(&self) { ... } }

section:: enums
%% id: 79231c78c02d859d %%

### What is Option<T> in Rust and why does it exist?

Option<T> is a standard library enum with two variants: Some(T) (a value is present) and None (no value). It replaces null: Rust has no null value, so the type system forces you to handle the absence case explicitly.

section:: option
%% id: c9ff3979f14de868 %%

### What are the two variants of Option<T>?

Some(T) - wraps a value of type T. None - indicates absence of a value. Both are in the prelude, so you can use them without a use statement.

section:: option
%% id: 8f730753db32e41b %%

### Why can't you use an Option<T> value directly as if it were a T?

They are different types. The compiler will reject code that tries to use Option<i32> where i32 is expected. You must extract the inner value (via match, if let, or Option methods) before using it.

section:: option
%% id: f99f4630310cbabc %%

### What does Rust's match expression do?

Compares a value against a series of patterns in order and executes the code of the first matching arm. It is similar to switch in other languages but exhaustive and more powerful.

section:: match
%% id: e931983c0c1a8b5b %%

### What does "exhaustive" mean in the context of match?

Every possible value of the type being matched must be covered by some arm. If any case is missing, the compiler rejects the code.

section:: match
%% id: 5bbfb8b3ee8a1bae %%

### How do match arms bind to data inside an enum variant?

The pattern in the arm can include variable names that capture the data. Example: match coin { Coin::Quarter(state) => println!("{:?}", state), _ => (), }

section:: match
%% id: f645858ad0a38684 %%

### What is the difference between the _ and other catch-all patterns in match?

other binds the unmatched value to a variable so you can use it. _ discards the value without binding it. Use _ when you don't need the value in the catch-all arm.

section:: match
%% id: e25ecb55b1810e9b %%

### How do you use match with Option<T>?

Match on the Option value and handle both variants: match some_option { Some(i) => i + 1, None => 0, }

section:: match
%% id: 13e5b0eaed82a70d %%

### What is if let syntax in Rust?

A concise alternative to match when you only care about one pattern. Example: if let Some(x) = some_option { println!("{x}"); } It runs the block when the pattern matches and optionally has an else clause.

section:: if-let
%% id: 469e890fb5aec344 %%

### When should you prefer if let over match?

When you only care about one variant and want to avoid boilerplate match arms for the other cases. Trade-off: you lose exhaustiveness checking.

section:: if-let
%% id: 6f3fa35cf3c0214d %%

### What is let...else syntax in Rust?

let PATTERN = EXPR else { /* must diverge */ }; Binds variables from the pattern in the surrounding scope. If the pattern does not match, the else block runs and must diverge (return, break, continue, or panic).

section:: if-let
%% id: 7dcbfd27ea6a526a %%

### What does "must diverge" mean in a let...else else block?

The else block must not complete normally - it must exit the current scope or function via return, break, continue, or a diverging function like panic! or loop {}. This is enforced at compile time.

section:: if-let
%% id: dbe286c8d80cc07e %%

### How is let...else different from if let?

if let binds variables only inside its block. let...else binds variables in the surrounding scope (outside the else block), making it useful for guard clauses / early returns without deep nesting.

section:: if-let
%% id: a019fbcdd8a9cfe4 %%

### What is a match guard?

An extra if condition on a match arm: match num { x if x < 0 => "negative", x => "non-negative", } The arm only matches if both the pattern and the guard condition are true.

section:: match
%% id: 269ae3f5c93393e5 %%

### How do enum variants differ from structs in terms of type?

Each enum variant is NOT its own type - all variants share the enum type. You cannot write a function that accepts only one variant of an enum as a typed parameter (without a wrapper). Structs, by contrast, are each their own distinct type.

section:: enums
%% id: 1e7bc3b07a8f39fe %%

### Why is Rust's approach to null (via Option<T>) safer than null in other languages?

Using a nullable value without checking it causes runtime crashes (NullPointerException, segfault) in many languages. Rust's type system makes Option<T> and T different types, so you are forced to handle the None case at compile time before using the value.

section:: option
%% id: a7bbe196c098f4e6 %%
