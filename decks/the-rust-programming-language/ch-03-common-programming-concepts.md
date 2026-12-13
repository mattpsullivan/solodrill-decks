---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 3
title: Common Programming Concepts
deck: "The Rust Programming Language::Ch 03"
---

# Chapter 3: Common Programming Concepts

## Pre-reading summary

### Overview

Chapter 3 covers the foundational building blocks present in virtually every programming language - variables, data types, functions, comments, and control flow - but explained through Rust's specific rules and conventions. The chapter is deliberately broad: it establishes the vocabulary and syntax you will use in every subsequent chapter.

The chapter opens with variables and mutability. Variables are immutable by default in Rust (`let x = 5`), and the compiler enforces this. To allow reassignment you must explicitly opt in with `mut`. Constants (`const`) differ from immutable variables in that they must have an annotated type, can be declared in any scope including global, and can only be set to constant expressions. Shadowing - declaring a new `let` binding with the same name - lets you reuse a name for a transformed value while still keeping the result immutable, and unlike `mut` it allows changing the type of the binding.

Data types are divided into scalar (integers, floats, booleans, characters) and compound (tuples, arrays). Rust's integer types are named by sign and width (e.g., `i32`, `u8`, `usize`). The default integer is `i32`; the default float is `f64`. Integer overflow panics in debug builds and wraps in release builds. Characters are full Unicode scalar values (4 bytes). Tuples group mixed types and can be destructured or accessed by index (`.0`, `.1`, …). Arrays have a fixed length and a single element type; they live on the stack and panic with a runtime bounds check on out-of-bounds access.

Functions use `fn` and snake_case naming. Parameter types must always be declared. Rust distinguishes *statements* (which do not return a value) from *expressions* (which do). Function bodies end in an expression to return a value implicitly; adding a semicolon converts the expression to a statement and returns `()` instead. The return type is declared after `->`.

Control flow covers `if` expressions (conditions must be `bool`; no automatic coercion), chained `else if`, using `if` in a `let` binding, and three loop types: `loop` (infinite, can return a value via `break expr`), `while` (condition-checked), and `for` (idiomatic iteration over collections or ranges). Loop labels disambiguate `break`/`continue` in nested loops.

### Key Concepts

- Immutable variables by default; `mut` to opt into mutability
- `const` - always immutable, type annotation required, compile-time constant expression only
- Shadowing - create new `let` with same name; allows type changes; still immutable
- Scalar types: integers (`i8`–`i128`, `u8`–`u128`, `isize`, `usize`), floats (`f32`, `f64`), `bool`, `char`
- Integer overflow: panic in debug, two's complement wrap in release
- Compound types: tuples (mixed types, fixed length) and arrays (single type, fixed length)
- `unit` type `()` - empty tuple, implicit return when no value
- Statements vs. expressions - expressions return values; no semicolon on the last expression of a function body returns it
- Function signatures require explicit parameter types; return type declared with `->`
- `if` is an expression; condition must be `bool`
- `loop`, `while`, `for` - `for` is preferred for collections; loop labels for nested break/continue
- `break value` to return a value from a `loop`

### Prerequisites

- Chapters 1 and 2 (basic Rust setup, `let`, `mut`, type annotation syntax)
- General programming familiarity with variables, functions, and conditionals

### Learning Objectives

After reading this chapter, you will be able to:

- Declare mutable and immutable variables, constants, and shadowed bindings
- Identify and use Rust's scalar and compound data types with correct type annotations
- Write functions with typed parameters and explicit return types
- Explain the difference between statements and expressions and why it matters for return values
- Use `if`, `loop`, `while`, and `for` to control program flow
- Use loop labels to break out of specific nested loops
- Return values from a `loop` using `break`

## Flashcards

### What is the default mutability of a variable declared with let in Rust?

Immutable. Once bound, the value cannot be reassigned. Use let mut to allow reassignment.

section:: variables
%% id: 5e25dcad962bad41 %%

### How does a Rust constant differ from an immutable let variable?

Constants: declared with const, type annotation is mandatory, must be set to a compile-time constant expression, can be declared in global scope, valid for the entire program lifetime. let variables: type can be inferred, evaluated at runtime, scoped locally.

section:: variables
%% id: 264c271b290a552f %%

### What is shadowing in Rust and how does it differ from mut?

Shadowing creates a new variable with the same name using let again. Unlike mut, shadowing allows changing the type and keeps the variable immutable after transformation. mut only allows reassignment within the same type.

section:: variables
%% id: e580ddfd0b025155 %%

### What are Rust's four scalar data types?

1. Integers (i8–i128, u8–u128, isize, usize) 2. Floating-point (f32, f64) 3. Boolean (bool: true/false) 4. Character (char - 4-byte Unicode scalar value)

section:: data-types
%% id: 3b5cb72222b36eac %%

### What are Rust's default numeric types when no type annotation is given?

Integer defaults to i32. Float defaults to f64.

section:: data-types
%% id: 8829d23d27a5557f %%

### What happens on integer overflow in Rust?

In debug builds: the program panics at runtime. In release builds (--release): integers wrap around using two's complement (e.g., u8 value 256 becomes 0). Relying on wrapping is considered an error.

section:: data-types
%% id: 9c9904a9e1a940bc %%

### What is the difference between a tuple and an array in Rust?

Tuple: fixed length, can hold values of different types, access with .0/.1/... or destructuring. Array: fixed length, all elements must be the same type, access with [index], lives on the stack.

section:: data-types
%% id: bf256b1615a24207 %%

### How do you declare an array type and initialize all elements to the same value?

Type annotation: let a: [i32; 5] = [1, 2, 3, 4, 5];  Initialize with repeated value: let a = [3; 5]; // [3, 3, 3, 3, 3]

section:: data-types
%% id: 70a78e9a740b1d57 %%

### What is the unit type () in Rust?

The empty tuple type, written (). It represents "no value." Functions that don't explicitly return a value implicitly return (). Statements evaluate to ().

section:: functions
%% id: f1ceceb262d4ceb7 %%

### What is the difference between a statement and an expression in Rust?

Statement: performs an action, does not return a value (e.g., let y = 6;). Expression: evaluates to a value (e.g., 5 + 6, a function call, a block {}). Adding a semicolon to an expression makes it a statement.

section:: functions
%% id: 8a1f20521dfd60fa %%

### How does a Rust function return a value?

The return value is the value of the final expression in the function body (no semicolon). The return type is declared with ->. You can also return early with the return keyword.

section:: functions
%% id: 5133caa08d79c529 %%

### What happens if you add a semicolon to the last expression in a function body?

It turns the expression into a statement, which returns () instead of the value. If the function's declared return type is not (), this causes a compile-time type mismatch error.

section:: functions
%% id: 75d13bec7bb02e01 %%

### What must the condition in a Rust if expression always be?

A bool. Rust does not automatically coerce other types to bool (unlike Ruby or JavaScript). Writing if number {} where number is an integer is a compile error.

section:: control-flow
%% id: 146c11980c9900c5 %%

### How can you use if as an expression in Rust?

let number = if condition { 5 } else { 6 };  Both arms must evaluate to the same type. If types differ, Rust gives a compile-time error.

section:: control-flow
%% id: 432563826290c218 %%

### What are Rust's three loop types and when should you use each?

loop: infinite loop; use when retrying an operation or when you need to return a value with break. while: loop while a condition is true. for: iterate over a collection or range; preferred for safety and conciseness.

section:: control-flow
%% id: 8fee602b4e0e5333 %%

### How do you return a value from a loop in Rust?

Place the value after break: let result = loop { ... break counter * 2; };

section:: control-flow
%% id: 7296a92b8a7e3c70 %%

### What are loop labels and how are they used?

Labels mark a specific loop with a name starting with a single quote (e.g., 'outer: loop { ... }). break 'outer; or continue 'outer; then applies to the labeled loop, not the innermost one.

section:: control-flow
%% id: 980af5cd21ee5ebf %%

### How do you idiomatically iterate over a range in reverse in Rust?

for number in (1..4).rev() { ... }  (1..4) is an exclusive range; .rev() reverses it.

section:: control-flow
%% id: 0c97b7a776d17709 %%

### What naming convention does Rust use for functions and variable names?

snake_case - all lowercase with underscores between words (e.g., calculate_length, my_variable).

section:: functions
%% id: 273b5655a770ca8f %%

### What are the two primitive compound types in Rust?

Tuples (fixed length, mixed types) and arrays (fixed length, single type). Both are stack-allocated.

section:: data-types
%% id: aa304ae1d381435d %%
