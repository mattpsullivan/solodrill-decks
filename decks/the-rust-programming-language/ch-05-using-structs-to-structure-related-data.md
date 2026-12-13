---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 5
title: Using Structs to Structure Related Data
deck: "The Rust Programming Language::Ch 05"
---

# Chapter 5: Using Structs to Structure Related Data

## Pre-reading summary

### Overview

Chapter 5 introduces structs - Rust's primary mechanism for grouping related data into a named, cohesive type. Structs are one of the building blocks for creating custom types, and this chapter shows how to define them, instantiate them, and attach behavior through methods.

A struct is defined with the `struct` keyword followed by a name and a set of named fields with their types. Instances are created by specifying values for each field. Two convenience syntaxes reduce boilerplate: **field init shorthand** (when a variable and field share the same name, you can write just the name once), and **struct update syntax** (`..other_instance`) to fill remaining fields from an existing instance while overriding specific ones.

The chapter also covers two special struct forms: **tuple structs** (named tuples without field names, useful for creating distinct types from the same underlying data) and **unit-like structs** (no fields, useful for implementing traits without storing data).

A key ownership consideration: structs that own their data (using `String` rather than `&str`) are straightforward. Using references in struct fields requires lifetime annotations - a topic deferred to Chapter 10.

The second half of the chapter teaches methods. Methods are defined inside `impl` blocks and take `self` (or `&self` or `&mut self`) as their first parameter. Using `&self` borrows the instance immutably; `&mut self` borrows mutably; taking `self` (rare) consumes the instance. Rust applies **automatic referencing and dereferencing** when calling methods, so `rect.area()` works whether `rect` is a value, a reference, or a mutable reference.

Methods can take additional parameters beyond `self`. **Associated functions** (defined in `impl` without `self`) are called with `::` syntax and commonly serve as constructors (e.g., `Rectangle::square(30)`). A type can have multiple `impl` blocks.

The chapter uses a running `Rectangle` example to motivate structs and illustrate `#[derive(Debug)]`, `{:?}` and `{:#?}` formatting, and the `dbg!` macro for inspecting values during development.

### Key Concepts

- `struct` definition with named fields and types
- Struct instantiation with field: value pairs; all fields must be set
- Field init shorthand - omit value when variable name matches field name
- Struct update syntax `..other` - copy remaining fields from another instance (moves non-Copy fields)
- Tuple structs - named without field names; accessed by index `.0`, `.1`
- Unit-like structs - no fields; useful for trait implementations
- Structs that own heap data (prefer `String` over `&str` in fields to avoid lifetime complexity)
- `#[derive(Debug)]` and `{:?}` / `{:#?}` for debug printing
- `dbg!` macro - prints file, line, expression, and value to stderr; returns ownership of the value
- `impl` blocks - define methods and associated functions on a struct
- Methods: first parameter is `self`, `&self`, or `&mut self`
- Automatic referencing/dereferencing on method calls
- Associated functions (no `self`): called with `TypeName::function_name()`
- Multiple `impl` blocks allowed for the same type

### Prerequisites

- Chapters 1–4 (variables, functions, ownership, references)
- Understanding of when to use `&T` vs owned `T`

### Learning Objectives

After reading this chapter, you will be able to:

- Define and instantiate structs with named fields
- Use field init shorthand and struct update syntax to reduce boilerplate
- Choose between named-field structs, tuple structs, and unit-like structs
- Derive the `Debug` trait and use `{:?}`, `{:#?}`, and `dbg!` for debugging
- Define methods on structs using `impl` blocks with `&self`, `&mut self`, or `self`
- Define associated functions (including constructors) using `impl` without `self`
- Explain automatic referencing and dereferencing in method calls

## Flashcards

### How do you define a struct in Rust?

Use the struct keyword followed by a name and a block of field: Type pairs. Example: struct User { username: String, email: String, active: bool, }

section:: structs
%% id: b1bb784628e49a3b %%

### How do you create an instance of a struct?

Specify the struct name and then set each field with key: value syntax inside curly braces. You must provide values for all fields. Example: let u = User { email: String::from("a@b.com"), username: String::from("user"), active: true };

section:: structs
%% id: c0e08ebed774cde0 %%

### What is field init shorthand in Rust structs?

When a function parameter or variable has the same name as a struct field, you can write just the field name once instead of field: field. Example: fn build(email: String) -> User { User { email, active: true } }

section:: structs
%% id: 25f041751b6d32b2 %%

### What is struct update syntax and what are its ownership implications?

..other_instance fills remaining fields from another instance. Fields that implement Copy are copied; fields that do not (like String) are moved, which invalidates the original instance for those fields.

section:: structs
%% id: 300a3045e573761f %%

### What is a tuple struct in Rust?

A struct defined with parenthesized types instead of named fields. Example: struct Color(i32, i32, i32); Elements are accessed by index (.0, .1, .2). Useful for creating distinct types from identical underlying data.

section:: structs
%% id: faddfcdbf6b333b9 %%

### What is a unit-like struct and when would you use one?

A struct with no fields: struct AlwaysEqual; It is useful when you need to implement a trait on a type but have no data to store. Instantiated as: let _x = AlwaysEqual;

section:: structs
%% id: cdd7c18c552be4c1 %%

### Why should struct fields generally use owned types like String rather than &str?

Using references in struct fields requires lifetime annotations to ensure the referenced data lives at least as long as the struct. Using owned types avoids this complexity. Lifetimes are covered in Chapter 10.

section:: structs
%% id: a478c1605e512777 %%

### What does #[derive(Debug)] do for a struct?

It auto-generates a Debug implementation, which allows the struct to be printed with {:?} (compact) or {:#?} (pretty-printed) in format strings.

section:: debug
%% id: a7b6571554cebc61 %%

### What is the difference between {:?} and {:#?} in a println! format string?

{:?} prints the Debug representation on one line. {:#?} pretty-prints it with indentation, making it easier to read for structs with many fields.

section:: debug
%% id: 7a9d2ff502241c63 %%

### What does the dbg! macro do?

Prints the file name, line number, expression, and resulting value to stderr, then returns ownership of the value. Useful for inspecting values inline without extracting them to separate variables. Example: let rect = dbg!(Rectangle { width: 30, height: 50 });

section:: debug
%% id: 319ce66d0d67806e %%

### How do you define a method on a struct?

Inside an impl StructName block, write a function whose first parameter is self, &self, or &mut self. Example: impl Rectangle { fn area(&self) -> u32 { self.width * self.height } }

section:: methods
%% id: f1e5196e85282a3e %%

### What is the difference between self, &self, and &mut self as a method receiver?

&self: borrows the instance immutably (most common, read-only access). &mut self: borrows the instance mutably (can modify fields). self: takes ownership of the instance (consumes it; rare).

section:: methods
%% id: 7d86a81c399e81f6 %%

### What is automatic referencing and dereferencing in Rust method calls?

When you call a method, Rust automatically adds &, &mut, or * so the receiver matches the method signature. So rect.area() works whether rect is a value, &Rectangle, or &mut Rectangle.

section:: methods
%% id: 5ee95adce066b47e %%

### What is an associated function in Rust and how does it differ from a method?

An associated function is defined in an impl block but does not take self as its first parameter. It is called with :: syntax: Rectangle::square(30). Commonly used as constructors returning Self.

section:: methods
%% id: 73e72c2ec32b35f1 %%

### What does Self refer to inside an impl block?

Self is an alias for the type being implemented. It is commonly used in associated functions that act as constructors: fn square(size: u32) -> Self { Self { width: size, height: size } }

section:: methods
%% id: c8d7bda03a048f63 %%

### Can a type have multiple impl blocks?

Yes. A type can have any number of impl blocks and they are all valid. There is usually no reason to split them, but it is sometimes useful with generics and traits (Chapter 10).

section:: methods
%% id: 2bdc17a64aa32b57 %%

### How do you call an associated function vs. a method in Rust?

Method: instance.method_name() - called on an instance with dot notation. Associated function: TypeName::function_name() - called on the type with :: notation.

section:: methods
%% id: 6ea9816c1ad80676 %%

### What happens if you try to access a field of a struct instance that is not mutable when the field needs to be changed?

The compiler rejects it. To mutate a field, the entire instance must be declared with let mut. Rust does not allow marking individual fields as mutable.

section:: structs
%% id: 6425242b4cc7118b %%

### How do you access a struct's fields?

Using dot notation: instance.field_name. If the instance is mutable, you can also assign to it: instance.field_name = new_value;

section:: structs
%% id: acb10fbc68f60817 %%

### What is the Rectangle example used to illustrate in Chapter 5?

It demonstrates the progression from passing loose variables, to tuples, to a named struct - showing how structs add clarity by naming the relationship between data. It also motivates methods (encapsulating behavior with data) and the Debug trait.

section:: structs
%% id: 9dd4afe2a6c3016f %%
