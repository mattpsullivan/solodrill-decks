---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 11
title: Writing Automated Tests
deck: "The Rust Programming Language::Ch 11"
---

# Chapter 11: Writing Automated Tests

## Pre-reading summary

### Overview

Chapter 11 covers Rust's built-in testing framework. While Rust's type system and ownership rules catch many bugs at compile time, they cannot verify that your code behaves correctly - that's the job of tests.

**Writing tests:** A test in Rust is any function annotated with `#[test]`. Running `cargo test` compiles and runs all such functions. A test passes if the function completes without panicking; it fails if it panics. The test macros are: `assert!(expr)` - panics if `expr` is false; `assert_eq!(left, right)` and `assert_ne!(left, right)` - compare for equality/inequality and print both values on failure (requires `PartialEq` and `Debug`). All three accept an optional custom failure message as additional arguments (passed to `format!`). The `#[should_panic]` attribute inverts the logic: the test passes only if the function panics. Add `expected = "substring"` to `#[should_panic]` to also verify that the panic message contains a specific string. Tests can also return `Result<(), E>` - returning `Ok(())` passes, returning `Err` fails; this enables using `?` inside tests.

**Controlling test runs:** `cargo test` runs all tests in parallel by default (using threads). Common options: `cargo test -- --test-threads=1` to run sequentially; `cargo test -- --show-output` to display output from passing tests (output is captured by default); `cargo test some_name` to run only tests whose name contains the given string; `#[ignore]` attribute to skip slow tests normally; `cargo test -- --ignored` to run only the ignored tests.

**Test organization:** Rust distinguishes two kinds of tests. *Unit tests* live in the same source file as the code under test, inside a module annotated with `#[cfg(test)]`. This annotation tells Cargo to compile and include that module only when running `cargo test`. The `use super::*;` glob brings parent module items into scope. Because the tests module is a child of the module being tested, it can access private functions. *Integration tests* live in a `tests/` directory at the project root. Each file in `tests/` is compiled as a separate crate, so it can only call public API. No `#[cfg(test)]` is needed. Shared helper code for integration tests should be placed in `tests/common/mod.rs` (not `tests/common.rs`) so it is not treated as a test file. Integration tests are only possible for library crates - binary crates have no public API to import.

### Key Concepts

- `#[test]` - marks a function as a test; `cargo test` finds and runs all test functions
- Test passes if function completes; fails if it panics
- `assert!(expr)` - panics if false
- `assert_eq!(left, right)` / `assert_ne!(left, right)` - equality checks; print values on failure; require `PartialEq + Debug`
- Custom failure messages: additional `format!`-style args to any assert macro
- `#[should_panic]` - test passes only if the function panics; `expected = "str"` checks message
- Tests returning `Result<(), E>` - `Ok` passes, `Err` fails; enables `?` in tests
- `cargo test` runs all tests in parallel threads by default
- `cargo test -- --test-threads=1` - run sequentially
- `cargo test -- --show-output` - show stdout from passing tests
- `cargo test name_filter` - run tests whose name contains the filter string
- `#[ignore]` - skip a test normally; `cargo test -- --ignored` to run only ignored tests
- Unit tests: in same file as code, inside `#[cfg(test)] mod tests { use super::*; }`
- `#[cfg(test)]` - compile the module only during `cargo test`, not `cargo build`
- Unit tests can access private functions (child module can access parent items)
- Integration tests: in `tests/` directory, each file is its own crate, public API only
- Shared helper code for integration tests: use `tests/common/mod.rs` not `tests/common.rs`
- Integration tests are not possible for binary-only crates

### Prerequisites

- Chapters 1–10 (functions, modules, structs, traits, generics, Result/Option)
- Understanding of `#[cfg(test)]` as a conditional compilation attribute

### Learning Objectives

After reading this chapter, you will be able to:

- Write test functions using `#[test]` and the assert macros
- Use `#[should_panic]` with and without an expected message
- Write tests that return `Result<(), E>` and use `?`
- Run subsets of tests by name filter, skip tests with `#[ignore]`, and control parallelism
- Organize unit tests in `#[cfg(test)]` modules within source files
- Explain why unit tests can access private functions
- Create integration tests in the `tests/` directory
- Organize shared integration test helper code using `tests/common/mod.rs`

## Flashcards

### How do you mark a function as a test in Rust?

Add the #[test] attribute on the line before the fn declaration. cargo test finds and runs all functions with this attribute.

section:: writing-tests
%% id: f812c9babcf0b06e %%

### When does a Rust test pass vs. fail?

A test passes if the test function completes without panicking. It fails if the function panics for any reason (including failed assert! calls).

section:: writing-tests
%% id: 4444418ce86d114c %%

### What does assert! do?

assert!(expression) panics (failing the test) if the expression evaluates to false. If it evaluates to true, nothing happens and the test continues.

section:: writing-tests
%% id: 55496e580cc4e285 %%

### What is the difference between assert_eq! and assert_ne!?

assert_eq!(left, right) passes if the two values are equal and panics with both values printed if they are not. assert_ne!(left, right) passes if the values are not equal and panics if they are. Both require the values to implement PartialEq and Debug.

section:: writing-tests
%% id: f34c3bb18b140ade %%

### Why do assert_eq! and assert_ne! require PartialEq and Debug?

PartialEq is needed to compare the two values. Debug is needed to print the values in the failure message so you can see what went wrong.

section:: writing-tests
%% id: 00de941c793a672f %%

### How do you add a custom failure message to an assert macro?

Pass additional format!-style arguments after the required arguments: assert!(result.contains("Carol"), "Greeting was `{result}`");  The extra args are passed to format! to build the message.

section:: writing-tests
%% id: bf522a084ea6e3a8 %%

### What does #[should_panic] do?

The test passes only if the test function panics. It fails if the function completes without panicking. Used to verify that error conditions trigger a panic as expected.

section:: writing-tests
%% id: 0b870c56bf9c4b23 %%

### How do you make a #[should_panic] test verify a specific panic message?

Add an expected parameter: #[should_panic(expected = "less than or equal to 100")]  The test harness checks that the panic message contains the provided substring.

section:: writing-tests
%% id: bc309423554b5701 %%

### How do you write a test that returns Result<T, E> and what is the benefit?

Change the test function signature to return Result<(), String> (or similar). Return Ok(()) on success and Err(...) on failure. This allows using the ? operator inside the test body for concise error propagation.

section:: writing-tests
%% id: d5e7a38e11d2d135 %%

### Can you use #[should_panic] on a test that returns Result?

No. For tests returning Result, to assert an operation returns an Err variant, use assert!(value.is_err()) instead of should_panic.

section:: writing-tests
%% id: 11e13dadceb7f2b1 %%

### How does cargo test run tests by default?

It runs all tests in parallel using multiple threads, captures standard output from tests, and reports each test as passed or failed.

section:: running-tests
%% id: 5f4e6184c04415b5 %%

### How do you run tests sequentially (one at a time)?

cargo test -- --test-threads=1  The -- separates cargo test arguments from arguments that go to the test binary.

section:: running-tests
%% id: db393a29da37d338 %%

### How do you see stdout output from passing tests?

cargo test -- --show-output  By default, output from passing tests is captured and hidden. This flag shows it.

section:: running-tests
%% id: ff532b5836a921c9 %%

### How do you run only a subset of tests by name?

Pass a string to cargo test: cargo test add  This runs all tests whose name contains "add". Only one filter string is accepted.

section:: running-tests
%% id: e346573b6bbcf591 %%

### How do you skip a slow test during normal test runs?

Add #[ignore] after #[test] on the test function. The test is then excluded from normal cargo test runs (shown as "ignored" in output). Run cargo test -- --ignored to run only ignored tests.

section:: running-tests
%% id: 8c334cd8d09115bb %%

### What is the difference between unit tests and integration tests in Rust?

Unit tests: live in the same file as the code, inside #[cfg(test)] modules, can test private functions. Integration tests: live in the tests/ directory, compiled as separate crates, can only call public API, test multiple modules working together.

section:: test-organization
%% id: 8e0905aa02cb65ea %%

### What does #[cfg(test)] do on the tests module?

It tells the compiler to compile and include that module only when running cargo test. It is excluded from normal cargo build output, saving compile time and binary size.

section:: test-organization
%% id: 9fdd0d6e42161588 %%

### Can unit tests in Rust access private functions?

Yes. The tests module is a child module of the module being tested. Child modules can access items from their parent modules, including private ones. This is Rust's normal module privacy rule.

section:: test-organization
%% id: de01ad3a7999361b %%

### Where do integration tests live and how do they differ from unit tests structurally?

Integration tests live in a tests/ directory at the project root. Each file is compiled as a separate crate. They do not need #[cfg(test)]. They must bring library items into scope with use statements. They can only call public API.

section:: test-organization
%% id: b9b42e9d8164f8d1 %%

### How do you share helper functions across multiple integration test files without them appearing as test sections?

Place the shared code in tests/common/mod.rs (not tests/common.rs). Files in subdirectories of tests/ are not treated as integration test files by Cargo and don't appear in test output.

section:: test-organization
%% id: f788f9c76aaaea9b %%
