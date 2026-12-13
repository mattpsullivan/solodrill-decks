---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 1
title: Getting Started
deck: "The Rust Programming Language::Ch 01"
---

# Chapter 1: Getting Started

## Pre-reading summary

### Overview

Chapter 1 sets up your Rust development environment and introduces the two primary ways to write and run Rust programs. It begins with installation via `rustup`, the official Rust toolchain manager, which handles downloading the compiler, keeping it updated, and managing multiple Rust versions. Installation on Linux/macOS uses a one-line curl command; on Windows it requires downloading an installer that also sets up the Visual Studio build tools needed for linking.

After installation you write the canonical "Hello, world!" program by creating a `main.rs` file, compiling it with `rustc`, and running the resulting binary. This illustrates the two-step compile-then-run model: Rust is an ahead-of-time compiled language, meaning the executable can be distributed and run on machines without Rust installed - unlike interpreted languages such as Python or Ruby.

The second half of the chapter introduces Cargo, Rust's integrated build system and package manager. Cargo is the standard tool for all real Rust projects. It creates a consistent project layout (`src/` for source files, `Cargo.toml` for configuration), manages external library dependencies (called crates), and provides four essential commands: `cargo new` (scaffold a project), `cargo build` (compile), `cargo run` (compile and execute in one step), and `cargo check` (verify compilation without producing a binary - fast for iterative development). Two build profiles exist: the default debug profile (fast compilation, no optimizations) and the release profile (`cargo build --release`, slower compilation, fast runtime).

By the end of this short chapter you have a working Rust environment and understand the complete edit-compile-run cycle that all subsequent chapters build on.

### Key Concepts

- `rustup` - the Rust toolchain installer and version manager
- `rustc` - the Rust compiler (used directly for simple single-file programs)
- Ahead-of-time compilation - binaries run without a Rust installation
- Cargo - build system and package manager bundled with Rust
- `Cargo.toml` - TOML-format project manifest (name, version, edition, dependencies)
- `cargo new` / `cargo build` / `cargo run` / `cargo check`
- Debug vs. release build profiles
- `Cargo.lock` - lockfile that pins exact dependency versions for reproducible builds
- `rustup update` / `rustup self uninstall` - keeping Rust current or removing it
- `rustup doc` - opens locally installed API documentation in the browser

### Prerequisites

No prior Rust knowledge required. Basic comfort with a command-line terminal (running commands, navigating directories) is assumed.

### Learning Objectives

After reading this chapter, you will be able to:

- Install and update Rust using `rustup` on any major operating system
- Write, compile, and run a minimal Rust program using `rustc` directly
- Create a new Cargo project and understand the generated file structure
- Build and run a Cargo project using `cargo build`, `cargo run`, and `cargo check`
- Explain the difference between debug and release build profiles
- Locate and read offline Rust documentation with `rustup doc`

## Flashcards

### What tool is used to install and manage Rust versions?

rustup - the official Rust toolchain installer and version manager. Install on Linux/macOS with: curl --proto '=https' --tlsv1.2 https://sh.rustup.rs -sSf | sh

section:: installation
%% id: 1b6e1f3b10a24701 %%

### What command verifies that Rust is installed correctly?

rustc --version - prints the compiler version, commit hash, and date if Rust is on your PATH

section:: installation
%% id: 07a9a07049c3dbe5 %%

### How do you update Rust to the latest stable version?

rustup update

section:: installation
%% id: b9d2ff4e156a08fd %%

### How do you completely remove Rust and rustup from your system?

rustup self uninstall

section:: installation
%% id: 547f792b0f3038b5 %%

### What file extension do Rust source files use?

.rs (e.g., main.rs). Multi-word filenames use underscores: hello_world.rs

section:: hello-world
%% id: aee51675735a1722 %%

### What is the entry point of every Rust executable program?

The main function: fn main() { ... }. It always runs first.

section:: hello-world
%% id: e1c893d5b6b6daef %%

### What is rustc and when do you use it directly?

rustc is the Rust compiler. You invoke it directly (rustc main.rs) for simple single-file programs; Cargo is preferred for real projects.

section:: hello-world
%% id: edb1ad78eb547d58 %%

### What does the ! after println mean in Rust?

It indicates a macro call rather than a function call. println! is a macro; println (without !) would be a function.

section:: hello-world
%% id: 68ca1656c08702d1 %%

### What kind of language is Rust with respect to compilation?

Ahead-of-time compiled - you compile a program into a binary that can be run on machines without Rust installed, unlike interpreted languages.

section:: compilation
%% id: b0e658a2f1b1bc54 %%

### What is Cargo?

Rust's official build system and package manager. It handles building code, downloading dependencies (crates), and building those dependencies.

section:: cargo
%% id: b6019ba8e13e7e36 %%

### What command creates a new Cargo project?

cargo new <project-name> - creates a directory with Cargo.toml and src/main.rs, and initializes a Git repository.

section:: cargo
%% id: 3f48c3609b783bb3 %%

### What is Cargo.toml and what format does it use?

The project manifest file in TOML format. It contains [package] metadata (name, version, edition) and a [dependencies] section for listing crates.

section:: cargo
%% id: b45147efa36f76db %%

### What is the difference between cargo build and cargo run?

cargo build compiles the project and places the binary in target/debug/. cargo run compiles (if needed) and immediately executes the binary.

section:: cargo
%% id: 2ac2617844911413 %%

### What does cargo check do and why is it useful?

It verifies the code compiles without producing an executable - much faster than cargo build, so useful for catching errors during iterative development.

section:: cargo
%% id: 7f29b1c501d811aa %%

### What is the difference between a debug build and a release build in Cargo?

Debug (default): fast compilation, no optimizations, binary in target/debug/. Release (cargo build --release): slow compilation, optimized binary in target/release/.

section:: cargo
%% id: 668f291da512d641 %%

### What is Cargo.lock and why should you commit it?

A lockfile that records the exact versions of all dependencies used. Committing it ensures reproducible builds across machines and over time.

section:: cargo
%% id: 610bf5154dfaa179 %%

### Where does Cargo expect your source code to live?

Inside the src/ directory. The project root is for configuration files (Cargo.toml), README, licenses, and other non-code assets.

section:: cargo
%% id: 656a8504f16d6f9f %%

### How do you open the locally installed Rust documentation in your browser?

rustup doc

section:: installation
%% id: 98dc737ea0ef1be5 %%
