---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 7
title: Packages, Crates, and Modules
deck: "The Rust Programming Language::Ch 07"
---

# Chapter 7: Packages, Crates, and Modules

## Pre-reading summary

### Overview

Chapter 7 covers Rust's *module system* - the set of features that let you organize code as projects grow beyond a single file. The four key components are packages, crates, modules, and paths.

A **crate** is the smallest compilation unit. It comes in two forms: a *binary crate* (has a `main` function, compiles to an executable) and a *library crate* (no `main`, defines shared functionality). The **crate root** is the source file the compiler starts from (`src/main.rs` for binary crates, `src/lib.rs` for library crates). A **package** is a bundle of one or more crates described by a `Cargo.toml` file. A package can have at most one library crate and any number of binary crates (placed in `src/bin/`).

**Modules** let you control organization, scope, and privacy within a crate. You define a module with `mod name { ... }` or split it into a separate file by writing `mod name;` in the parent (the compiler looks for the code in `src/name.rs` or `src/name/mod.rs`). Module code is **private by default** - all items are inaccessible to parent modules unless marked `pub`. Child modules, however, can access items from their ancestor modules. The `pub` keyword on a module makes the module accessible, but its contents remain private until each item is also marked `pub`. For structs, `pub` on the struct does not make fields public (each field must be marked separately). For enums, `pub` makes all variants public.

**Paths** let you refer to items in the module tree. An *absolute path* starts with `crate::` (for items in the same crate) or the crate name (for external crates). A *relative path* starts from the current module using an identifier, `self`, or `super` (analogous to `..` in a filesystem path). The idiomatic convention is to use absolute paths and to bring a function's *parent module* into scope with `use` (not the function itself), while bringing structs and enums into scope by their full path.

The `use` keyword creates a local alias for a path. `pub use` re-exports the name, making it available to external callers under the new shorter path. You can alias imports with `as`, combine imports from the same prefix with nested paths (`use std::{cmp::Ordering, io};`), and import all public items with the glob operator (`use std::collections::*`).

### Key Concepts

- Crate: smallest compilation unit; binary (has `main`) vs. library (no `main`)
- Crate root: `src/main.rs` (binary) or `src/lib.rs` (library)
- Package: one `Cargo.toml` + one or more crates; at most one library crate
- `mod name { }` - inline module; `mod name;` - module in a separate file
- Module tree rooted at the implicit `crate` module
- Privacy: items are private to parent modules by default; use `pub` to expose
- Child modules can access ancestor items; parent modules cannot access child private items
- `pub` on a struct: struct is public, fields still private (annotate fields individually)
- `pub` on an enum: all variants become public
- Absolute paths: `crate::a::b` or `external_crate::a::b`
- Relative paths: `a::b`, `self::a::b`, `super::a::b`
- `use path;` - bring a name into scope as a local alias
- `pub use path;` - re-export: bring into scope AND make available to callers
- `use path as Alias;` - rename an import
- Nested paths: `use std::{io, cmp::Ordering};`
- Glob: `use module::*;` - imports all public items (use sparingly)
- File layout: `mod foo;` looks for `src/foo.rs` or `src/foo/mod.rs` (older style)

### Prerequisites

- Chapters 1–6 (Cargo basics, functions, structs, enums)
- Familiarity with `cargo new` and the basic Cargo project layout

### Learning Objectives

After reading this chapter, you will be able to:

- Explain the difference between a package, a crate, and a module
- Identify the crate root for binary and library crates
- Define modules inline and in separate files
- Read and construct absolute and relative paths to items in a module tree
- Apply `pub` correctly to modules, functions, structs (and their fields), and enums
- Use `super` to reference items in a parent module
- Write idiomatic `use` statements to bring paths into scope
- Re-export names with `pub use`
- Use nested paths and the glob operator to manage imports

## Flashcards

### What is a crate in Rust?

The smallest amount of code the Rust compiler considers at a time. A crate can be a binary crate (compiles to an executable, must have a main function) or a library crate (defines shared functionality, no main function).

section:: packages-crates
%% id: 4ffd06fa9de48cb0 %%

### What is the difference between a binary crate and a library crate?

Binary crate: compiles to an executable you can run; must have a main function. Library crate: defines functionality to be shared with other projects; no main function; does not compile to an executable on its own.

section:: packages-crates
%% id: c4c6fd263746e255 %%

### What is a package in Rust?

A bundle of one or more crates that provides a set of functionality. Described by a Cargo.toml file. A package can contain at most one library crate and any number of binary crates, but must contain at least one crate.

section:: packages-crates
%% id: 4afba68186016706 %%

### What are the crate roots for a Rust package?

src/main.rs is the crate root for the binary crate (named after the package). src/lib.rs is the crate root for the library crate (also named after the package). Additional binary crates can be placed in src/bin/.

section:: packages-crates
%% id: e177f107bbef29c7 %%

### What is the module tree in Rust?

A hierarchical tree of modules within a crate, rooted at the implicit module named crate. It mirrors a filesystem directory tree and determines how items are named and accessed.

section:: modules
%% id: 7d465e332c530ac2 %%

### How do you define a module in Rust?

Inline: mod name { /* items */ }. In a separate file: write mod name; in the parent file; the compiler looks for src/name.rs or src/name/mod.rs (older style).

section:: modules
%% id: 544e98a167ca41ba %%

### What is the default privacy of items in a Rust module?

Private to their parent modules by default. Child modules can access items from ancestors, but parent modules cannot access private items in child modules.

section:: privacy
%% id: 2bb5bafe23222231 %%

### What does pub do when applied to a module vs. its contents?

pub on a module allows code to refer to the module, but the module's contents remain private. You must also mark individual items inside the module as pub to make them accessible.

section:: privacy
%% id: 88070497b7c011f2 %%

### How does pub behave differently for structs vs. enums?

pub struct: the struct is public but each field is still private by default (annotate each field individually with pub). pub enum: making the enum public makes all its variants public automatically.

section:: privacy
%% id: 7dac5cb82502c956 %%

### What is an absolute path in Rust's module system?

A path that starts from the crate root. For items in the same crate it starts with the crate keyword: crate::module::item. For external crates it starts with the crate name.

section:: paths
%% id: 84ea4708a2f5c9bd %%

### What is a relative path in Rust's module system?

A path that starts from the current module. It begins with a module name (sibling), self (current module), or super (parent module), followed by :: separated identifiers.

section:: paths
%% id: f2459a5b9c3ea08b %%

### What does super do in a module path?

super starts a relative path from the parent module, analogous to .. in a filesystem path. Example: super::deliver_order() calls deliver_order from the parent module.

section:: paths
%% id: 77c38cecdd35f34c %%

### What is the idiomatic way to bring a function into scope with use?

Bring the function's parent module into scope, not the function itself: use crate::front_of_house::hosting; then call hosting::add_to_waitlist(). This makes it clear the function is not locally defined.

section:: use
%% id: a3ad813930e37cdd %%

### What is the idiomatic way to bring structs and enums into scope with use?

Specify the full path to the item: use std::collections::HashMap; then use HashMap directly. Exception: when two items have the same name, bring in their parent modules to disambiguate.

section:: use
%% id: d4ff23d51158eff3 %%

### What does pub use do?

Re-exports a name: brings it into the current scope AND makes it available for external code to import from this scope. Useful for exposing a simpler public API than the internal module structure.

section:: use
%% id: bd8dbb61e14f31de %%

### How do you rename an import with use?

Use the as keyword to provide a local alias: use std::io::Result as IoResult; The name IoResult is then available in this scope.

section:: use
%% id: 5b99900e6c11bf12 %%

### What is nested path syntax in use statements?

Combines multiple items from the same prefix into one use statement: use std::{cmp::Ordering, io}; or use std::io::{self, Write}; (self brings std::io itself into scope).

section:: use
%% id: b54648dcffda0fec %%

### What is the glob operator in use statements and when should you avoid it?

use module::*; brings all public items defined in module into the current scope. Avoid in general code because it makes it hard to see where names come from. Commonly used in test modules.

section:: use
%% id: 78846cbb27d6a5ef %%

### How does Rust know which file to look in when you write mod foo; without a body?

The compiler looks for the module's code in src/foo.rs or src/foo/mod.rs (older style). The mod declaration is only needed once; other files refer to the module via its path, not with another mod statement.

section:: modules
%% id: af79e3a0a6e52853 %%

### What is the privacy rule for struct fields when a struct is marked pub?

The struct itself is accessible, but each field is still private by default. You must annotate each field you want to expose with pub individually. If any field is private, the struct needs a public constructor (associated function) so external code can create instances.

section:: privacy
%% id: 471bef6879724e49 %%
