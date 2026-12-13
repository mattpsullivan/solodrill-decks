---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 9
title: Error Handling
deck: "The Rust Programming Language::Ch 09"
---

# Chapter 9: Error Handling

## Pre-reading summary

### Overview

Chapter 9 covers Rust's approach to error handling, which distinguishes between two categories of errors: *unrecoverable* errors (bugs that should stop the program) and *recoverable* errors (expected failure conditions the program can respond to). Rust uses `panic!` for the former and the `Result<T, E>` enum for the latter, with no exceptions.

**Unrecoverable errors with `panic!`:** Calling `panic!` prints a failure message, unwinds the stack (cleaning up data from each function), and exits. You can also configure Rust to abort immediately on panic (skipping cleanup) by setting `panic = 'abort'` in `Cargo.toml`. Panics can be triggered explicitly with the macro or implicitly by operations like out-of-bounds vector indexing. Setting the `RUST_BACKTRACE=1` environment variable shows a full call stack to locate the panic source.

**Recoverable errors with `Result<T, E>`:** The `Result` enum has two variants: `Ok(T)` for success and `Err(E)` for failure. You handle it with `match`, branching on the variant and binding the inner value. You can also nest `match` expressions to handle different error kinds (e.g., `io::ErrorKind::NotFound` vs. other errors). Shorthand methods reduce boilerplate: `.unwrap()` returns the `Ok` value or panics with a generic message; `.expect("msg")` does the same but with a custom message (preferred in production code for better diagnostics).

**Propagating errors with `?`:** When a function's implementation encounters an error it cannot handle, it can return the error to its caller - this is *error propagation*. The `?` operator placed after a `Result` expression does this automatically: if the value is `Ok`, it unwraps and continues; if it is `Err`, it calls the `From` trait to convert the error type and returns it from the enclosing function immediately. The `?` operator can be chained: `File::open("f.txt")?.read_to_string(&mut s)?`. It can only be used in functions that return `Result`, `Option`, or another type implementing `FromResidual`. `main` can return `Result<(), Box<dyn Error>>` to allow `?` at the top level.

**When to `panic!` vs. return `Result`:** Use `Result` when failure is expected and the caller should decide how to respond. Use `panic!` when the program is in an unrecoverable bad state (a violated contract, a bug that the caller cannot recover from, or code where you as the programmer know the `Err` variant is impossible). In examples and tests, `unwrap`/`expect` are acceptable. The type system itself can encode valid states, eliminating whole classes of checks: a `Guess` struct whose constructor validates the range means any function taking a `Guess` can trust the value is valid without re-checking.

### Key Concepts

- Two error categories: unrecoverable (`panic!`) and recoverable (`Result<T, E>`)
- `panic!` - unwind (default) or abort; `RUST_BACKTRACE=1` for stack trace
- `Result<T, E>` - `Ok(T)` success, `Err(E)` failure; handled with `match`
- `io::ErrorKind` - discriminate specific error kinds in nested match
- `.unwrap()` - panic if `Err`; `.expect("msg")` - same with custom message
- Error propagation: returning `Err` from a function to the caller
- `?` operator - unwrap `Ok` or early-return `Err` (converts error type via `From`)
- `?` requires the function return type to be compatible (`Result`, `Option`, `FromResidual`)
- `main` can return `Result<(), Box<dyn Error>>` to use `?`
- `panic!` is appropriate for contract violations, bugs, and impossible-`Err` situations
- Custom validation types (e.g., `Guess`) encode invariants in the type system

### Prerequisites

- Chapters 1–8 (enums, `match`, `Option<T>`, basic I/O)
- Understanding of `Result` from the guessing game (Chapter 2)

### Learning Objectives

After reading this chapter, you will be able to:

- Explain the difference between recoverable and unrecoverable errors in Rust
- Trigger and interpret a `panic!`, including using `RUST_BACKTRACE`
- Handle `Result<T, E>` with `match`, `.unwrap()`, and `.expect()`
- Match on specific error kinds using `io::ErrorKind`
- Propagate errors from a function using explicit `return Err(e)` or the `?` operator
- Chain `?` operator calls for concise error-propagating code
- Explain when to use `panic!` versus `Result`
- Design custom types that enforce invariants at construction time

## Flashcards

### What are the two categories of errors in Rust?

Unrecoverable errors: bugs that should stop the program immediately (handled with panic!). Recoverable errors: expected failures the program can respond to (handled with Result<T, E>). Rust has no exceptions.

section:: error-handling
%% id: b9ea21cd32b4b769 %%

### What does panic! do when called?

By default it prints a failure message, unwinds the stack (cleaning up each function's data), and exits the process. You can configure panic = 'abort' in Cargo.toml to skip cleanup and exit immediately instead.

section:: panic
%% id: dccadfff121f61b1 %%

### How do you get a backtrace when a panic occurs?

Set the RUST_BACKTRACE environment variable to any nonzero value before running: RUST_BACKTRACE=1 cargo run  Read the backtrace from the top until you see a file you wrote - that is the source of the panic.

section:: panic
%% id: cb688603af7e708b %%

### What are the two variants of Result<T, E>?

Ok(T) - operation succeeded; contains the success value of type T. Err(E) - operation failed; contains the error value of type E.

section:: result
%% id: c0ba04d44058c212 %%

### How do you handle a Result value with match?

match some_result { Ok(value) => { /* use value */ }, Err(error) => { /* handle error */ }, }  Both Result and its variants are in the prelude, so no use statement is needed.

section:: result
%% id: 49acd78f2c1b0598 %%

### How do you handle different error kinds when matching on Result?

Match on the Err variant's inner error kind: Err(error) => match error.kind() { ErrorKind::NotFound => { /* create file */ }, _ => panic!("Other error: {:?}", error), }

section:: result
%% id: 11136dbfc917d79f %%

### What does .unwrap() do on a Result?

If the Result is Ok(v), it returns v. If the Result is Err(e), it calls panic! with a generic error message. Use only when you are certain the operation will succeed or in examples/prototypes.

section:: result
%% id: 32ebb936a85db362 %%

### What does .expect("msg") do and why is it preferred over .unwrap() in production code?

Same as unwrap (returns Ok value or panics on Err), but lets you specify a custom panic message. The message conveys your assumption, making debugging easier when the assumption is wrong.

section:: result
%% id: 53c840cf1ed63818 %%

### What is error propagation in Rust?

Returning an error from a function to its caller, rather than handling the error inside the function. The caller then decides how to handle it. Implemented by returning Err(e) from the function.

section:: propagation
%% id: f78a3ea5ba343569 %%

### What does the ? operator do when applied to a Result?

If the value is Ok(v), it unwraps to v and the function continues. If the value is Err(e), it converts the error type via the From trait and returns the Err from the enclosing function immediately - equivalent to an early return.

section:: propagation
%% id: 640134e09de4edcf %%

### How does ? differ from match when propagating errors?

? additionally calls the From trait to convert the error type into the return type's error type. This allows one unified error type in the function's return while ? handles conversion automatically from different source error types.

section:: propagation
%% id: 1c17b5e840e5bd03 %%

### Can you use the ? operator in main? What return type is needed?

Yes, if main returns Result<(), Box<dyn Error>>. Box<dyn Error> means "any kind of error." When main returns Ok(()), the executable exits with 0; when it returns Err, it exits with a nonzero value.

section:: propagation
%% id: b3b62ed194470aa4 %%

### Can you use ? on Option<T>?

Yes, in a function that returns Option<T>. If the value is Some(v), it unwraps to v. If it is None, it returns None from the function. You cannot mix ? on Result and ? on Option in the same function without explicit conversion.

section:: propagation
%% id: bcd400e935314696 %%

### When should you use panic! instead of returning Result?

Use panic! when: the program is in an unrecoverable bad state (a contract is violated), the error is a bug that the caller cannot handle, or you as the programmer know the Err variant is logically impossible. Use Result when failure is expected and recoverable.

section:: guidelines
%% id: 0462d200d681df54 %%

### When is it acceptable to use unwrap or expect?

In examples and prototype code where robust error handling would obscure the concept being demonstrated. In tests, because a failing method call should cause the whole test to fail. When you have more information than the compiler and can guarantee the Result will be Ok.

section:: guidelines
%% id: acba30452e4353af %%

### What is a "bad state" in the context of panic! guidelines?

A situation where an assumption, guarantee, contract, or invariant has been broken - such as invalid values, contradictory values, or missing values being passed to your code - especially when it is unexpected rather than something that will happen occasionally.

section:: guidelines
%% id: 34894c2613e36218 %%

### What is the custom type validation pattern in Rust?

Create a struct whose field is private and whose constructor validates input, panicking if constraints are violated. Any function that accepts the type can trust the invariant holds without re-validating. Example: struct Guess { value: i32 } with Guess::new() validating 1..=100.

section:: guidelines
%% id: 68bb59f2961d17d7 %%

### What is the fs::read_to_string convenience function?

std::fs::read_to_string("filename") opens a file, creates a String, reads the file's contents into it, and returns Result<String, io::Error>. It combines File::open + read_to_string in one call.

section:: result
%% id: a7247595502cebef %%

### What does it mean that ? converts error types via the From trait?

When ? is used and the error type of the expression doesn't match the function's return error type, Rust calls the From::from function to convert it. As long as the target error type implements From<SourceError>, the conversion is automatic.

section:: propagation
%% id: 0bcdb5a7f1f57353 %%

### What happens when a panic occurs in a program compiled with panic = 'abort'?

The process terminates immediately without unwinding the stack or running destructors. Memory used by the program is cleaned up by the operating system. The binary is smaller because unwind machinery is excluded.

section:: panic
%% id: ba16afd1836e81f0 %%
