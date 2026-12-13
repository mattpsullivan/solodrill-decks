---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 2
title: Programming a Guessing Game
deck: "The Rust Programming Language::Ch 02"
---

# Chapter 2: Programming a Guessing Game

## Pre-reading summary

### Overview

Chapter 2 is a hands-on introduction to Rust through a complete working project: a number-guessing game. The program generates a random integer between 1 and 100, repeatedly prompts the user for a guess, and tells them whether their guess is too low, too high, or correct. It is intentionally practice-focused - concepts are introduced in context and explained just enough to keep moving, with deeper coverage deferred to later chapters.

The chapter walks through several key Rust ideas in sequence. First, it shows how to read user input using `io::stdin().read_line()`, which requires understanding mutable variables (`let mut`), references (`&mut`), and the `Result` type (an enum with `Ok` and `Err` variants that Rust uses to signal success or failure). The `.expect()` method is introduced as a simple way to crash on error with a message.

Next, the chapter demonstrates adding an external crate (`rand`) as a dependency by editing `Cargo.toml`. This shows how Cargo fetches and compiles crates from `crates.io`, how `Cargo.lock` pins versions for reproducible builds, and how `cargo update` works. The `rand::thread_rng().gen_range(1..=100)` call generates the secret number.

Comparing the guess to the secret number introduces `std::cmp::Ordering` (another enum: `Less`, `Greater`, `Equal`) and the `match` expression, Rust's powerful pattern-matching construct. Because the user's guess is a `String` and the secret number is an integer, the chapter demonstrates type conversion via `.trim().parse()` and shadowing (reusing a variable name for a converted value).

Finally, the chapter adds a `loop` for repeated guessing, a `break` to exit on a correct guess, and pattern matching on `parse()`'s `Result` to gracefully ignore non-numeric input instead of crashing.

### Key Concepts

- `let mut` vs. `let` - mutable vs. immutable variable binding
- `String::new()` and associated functions (`::` syntax)
- `io::stdin().read_line(&mut var)` - reading user input
- `Result` enum - `Ok` and `Err` variants; `.expect()` for panic-on-error
- External crates - adding dependencies in `Cargo.toml`, Cargo fetching from `crates.io`
- `Cargo.lock` and `cargo update` for dependency version management
- `rand::thread_rng().gen_range(1..=100)` - random number generation
- `std::cmp::Ordering` enum and the `match` expression
- Type conversion: `.trim().parse::<u32>()` and type annotations (`let guess: u32`)
- Variable shadowing - reusing a name for a transformed value
- `loop`, `break`, and `continue` - control flow
- Handling `Result` with `match` to skip invalid input gracefully

### Prerequisites

- Chapter 1 (Rust installation, basic Cargo workflow)
- Basic familiarity with variables and loops from any programming language

### Learning Objectives

After reading this chapter, you will be able to:

- Read text input from the user and store it in a mutable variable
- Add and use an external crate from `crates.io` in a Cargo project
- Use `match` expressions to branch on enum variants
- Convert a `String` to a numeric type and handle parse errors gracefully
- Use `loop`, `break`, and `continue` for iterative control flow
- Explain what variable shadowing is and when it is useful
- Describe how Rust's `Result` type signals success or failure

## Flashcards

### How do you declare a mutable variable in Rust?

Use the mut keyword: let mut guess = String::new();  Without mut, variables are immutable by default.

section:: variables
%% id: 0b25019c8491bceb %%

### What is the Rust prelude?

A set of items from the standard library automatically imported into every Rust program. Types and functions not in the prelude must be brought in with a use statement.

section:: prelude
%% id: 517f4491892f3d88 %%

### How do you read a line of text from standard input in Rust?

io::stdin().read_line(&mut some_string).expect("Failed to read line");  Requires use std::io; at the top.

section:: io
%% id: b88a6cec67d8f438 %%

### Why must you pass &mut guess (not &guess) to read_line?

read_line needs to modify the string to append the user's input, so the reference must be mutable. References are immutable by default.

section:: references
%% id: 10a51c7c1ae3347a %%

### What does the Result type represent in Rust?

An enum with two variants: Ok(value) indicating success, and Err(error) indicating failure. Many I/O and parsing operations return Result.

section:: error-handling
%% id: bc921b972dd5c01a %%

### What does .expect("msg") do on a Result value?

If the Result is Ok, it returns the contained value. If it is Err, it panics and prints the provided message. Used for simple crash-on-error handling.

section:: error-handling
%% id: 0585c88fa643c63c %%

### How do you add an external crate dependency in Cargo?

Add it under [dependencies] in Cargo.toml: rand = "0.8.5"  Then run cargo build to download and compile it.

section:: cargo-crates
%% id: 548ea06c0383a85d %%

### What is crates.io?

The official Rust package registry where open-source crates are published. Cargo fetches dependencies from it.

section:: cargo-crates
%% id: af0faf348839d89c %%

### What does cargo update do?

Ignores Cargo.lock and finds the latest compatible versions of all dependencies per the Cargo.toml version specs, then updates Cargo.lock.

section:: cargo-crates
%% id: 230fa9f06d757e8c %%

### How do you generate a random integer between 1 and 100 with the rand crate?

use rand::Rng;  rand::thread_rng().gen_range(1..=100)  The 1..=100 is an inclusive range expression.

section:: random-numbers
%% id: daf6d038d60c39b3 %%

### What is a match expression in Rust?

A control flow construct that compares a value against a series of patterns and executes the code associated with the first matching pattern. Similar to switch but exhaustive.

section:: match
%% id: 002885a82542d496 %%

### What are the three variants of std::cmp::Ordering?

Less, Greater, and Equal - returned by the .cmp() method when comparing two values.

section:: match
%% id: 8a606f5ef752a64f %%

### How do you compare two values and match on the result in Rust?

use std::cmp::Ordering;  match guess.cmp(&secret_number) {     Ordering::Less => println!("Too small!"),     Ordering::Greater => println!("Too big!"),     Ordering::Equal => println!("You win!"), }

section:: match
%% id: 821037e89f5124c8 %%

### How do you convert a String to a u32 in Rust?

let guess: u32 = guess.trim().parse().expect("Please type a number!");  trim() removes whitespace/newline; parse() converts the string; the type annotation tells Rust which numeric type to produce.

section:: type-conversion
%% id: e6ce4213c1ca0067 %%

### What is variable shadowing in Rust?

Declaring a new variable with the same name as an existing one. The new variable shadows (replaces) the old one in scope. Commonly used to convert a value from one type to another without needing a new name.

section:: shadowing
%% id: 82febfaaad55d795 %%

### How do you create an infinite loop in Rust and break out of it?

Use loop { ... } for an infinite loop. Use break; to exit the loop. Use continue; to skip to the next iteration.

section:: control-flow
%% id: 888d78c9c7cce275 %%

### How do you handle a parse error gracefully (without crashing) using match?

let guess: u32 = match guess.trim().parse() {     Ok(num) => num,     Err(_) => continue, };  The Err(_) arm catches any error and continues the loop instead of panicking.

section:: error-handling
%% id: 9c42f8ff8fe9016d %%

### What is the :: syntax used for in Rust (e.g., String::new())?

It calls an associated function - a function defined on a type itself rather than on an instance. new is a common associated function name for constructors.

section:: associated-functions
%% id: 8dee6ee1c33d6f7c %%

### What does {} do in a println! format string?

It is a placeholder for a value. The variable name can go inside (e.g., {guess}) to print that variable, or it can be empty with the value passed as an argument after the format string.

section:: printing
%% id: b2603cca9a64a7d9 %%
