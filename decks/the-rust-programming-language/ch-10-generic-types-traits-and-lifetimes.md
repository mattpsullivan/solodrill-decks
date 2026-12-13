---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 10
title: Generic Types, Traits, and Lifetimes
deck: "The Rust Programming Language::Ch 10"
---

# Chapter 10: Generic Types, Traits, and Lifetimes

## Pre-reading summary

### Overview

Chapter 10 covers three related tools that let Rust write flexible, reusable code without sacrificing compile-time safety: generics, traits, and lifetimes.

**Generics** allow functions, structs, enums, and methods to be parameterized over abstract types. The syntax places type parameter names (conventionally `T`, `U`, etc.) in angle brackets: `fn largest<T>(list: &[T]) -> &T`. Structs can be generic over one or multiple type parameters (`struct Point<T, U>`). Methods on generic structs are written with `impl<T> StructName<T>`, and you can additionally define `impl` blocks that only apply to a specific concrete type (e.g., `impl Point<f32>`). Generic code has **zero runtime cost**: Rust performs *monomorphization* at compile time, generating specialized versions of generic code for every concrete type used.

**Traits** define shared behavior - a set of method signatures that a type must implement. You define a trait with `trait TraitName { fn method(&self) -> ReturnType; }` and implement it with `impl TraitName for TypeName { ... }`. The *orphan rule* requires that either the trait or the type be local to your crate. Traits can have **default implementations** that types can use as-is or override. Default implementations can call other methods in the same trait. Traits are used as *trait bounds* to constrain generic type parameters: `fn notify<T: Summary>(item: &T)` or the shorthand `fn notify(item: &impl Summary)`. Multiple trait bounds use `+` syntax; complex bounds can be moved to a `where` clause. You can return `impl TraitName` from a function when only one concrete type is possible. **Blanket implementations** implement a trait for any type satisfying another trait bound (e.g., `impl<T: Display> ToString for T`).

**Lifetimes** are a kind of generic that annotate the relationships between the lifetimes of references, ensuring references remain valid. Every reference has a lifetime, but most are inferred by the compiler through *lifetime elision rules*. You must annotate lifetimes explicitly when the compiler cannot determine how the lifetimes of multiple references relate. Lifetime annotations have the syntax `'a` and appear after the `&`: `fn longest<'a>(x: &'a str, y: &'a str) -> &'a str`. This annotation says the returned reference lives at least as long as the shorter of `x` and `y`. Lifetime annotations don't change lifetimes - they describe relationships for the borrow checker. Structs that hold references also need lifetime annotations on every reference field. The three **lifetime elision rules** let the compiler infer lifetimes in common cases: (1) each parameter gets its own lifetime, (2) if there is one input lifetime, it propagates to outputs, (3) if one of the inputs is `&self`/`&mut self`, `self`'s lifetime propagates to outputs. The `'static` lifetime denotes that a reference can live for the entire program duration (all string literals are `'static`).

### Key Concepts

- Generics: `fn f<T>(...)`, `struct S<T>`, `enum E<T>`, `impl<T> S<T>`
- Monomorphization: compiler generates specialized code per concrete type; zero runtime cost
- Multiple type parameters: `struct Point<T, U>` - T and U can differ
- Method-level generic parameters: declared on `fn`, not on `impl`, for method-specific generics
- `trait TraitName { fn method(&self) -> Type; }` - defines shared behavior
- `impl TraitName for TypeName { ... }` - implement a trait on a type
- Orphan rule: either the trait or the type must be local to your crate
- Default trait implementations: provide a body in the trait definition; types can override
- `impl Trait` syntax - shorthand trait bound in function parameters and return types
- Trait bound syntax: `fn f<T: Trait1 + Trait2>(x: &T)`
- `where` clauses for readable trait bounds on multiple generics
- `-> impl Trait` - return a type implementing a trait (only one concrete type allowed)
- Blanket implementations: `impl<T: TraitA> TraitB for T`
- Lifetimes: `'a` annotations describe relationships between reference lifetimes
- Lifetime annotations don't change lifetimes - they describe constraints for the borrow checker
- Function lifetime syntax: `fn f<'a>(x: &'a str, y: &'a str) -> &'a str`
- Struct lifetime syntax: `struct S<'a> { field: &'a str }`
- Three lifetime elision rules (most cases don't need explicit annotations)
- `'static` - reference can live for the entire program; all string literals are `'static`

### Prerequisites

- Chapters 1–9 (ownership, references, structs, enums, traits used informally)
- Comfortable with `Option<T>` and `Result<T, E>` as motivating examples

### Learning Objectives

After reading this chapter, you will be able to:

- Define and use generic functions, structs, enums, and methods
- Explain monomorphization and why generics have no runtime cost
- Define traits and implement them on custom types
- Apply trait bounds to constrain generic type parameters
- Use `impl Trait` shorthand and `where` clauses for readable signatures
- Return `impl Trait` from a function
- Explain what a blanket implementation is and why the orphan rule exists
- Explain what lifetimes are and why they are needed for references in function signatures
- Write lifetime annotations on functions and structs
- Apply the three lifetime elision rules to determine when annotations are required
- Recognize the `'static` lifetime and explain when it is appropriate

## Flashcards

### What is monomorphization and why does it mean generics have zero runtime cost?

Monomorphization is the process the Rust compiler performs at compile time: it replaces generic code with specific versions for each concrete type actually used. The resulting machine code is identical to what you would have written by hand for each type - so there is no runtime overhead.

section:: generics
%% id: 664af4b1720d26a4 %%

### How do you define a generic function in Rust?

Declare the type parameter name in angle brackets between the function name and parameter list: fn largest<T>(list: &[T]) -> &T { ... }  T is a placeholder for any concrete type.

section:: generics
%% id: b45b9b9f0b6dc01b %%

### How do you define a generic struct with multiple type parameters?

struct Point<T, U> { x: T, y: U, }  This allows x and y to have different types. Each type parameter is declared inside the angle brackets.

section:: generics
%% id: 4f810dbdd0849fb3 %%

### How do you write methods on a generic struct?

Declare the generic parameter after impl: impl<T> Point<T> { fn x(&self) -> &T { &self.x } }  The T after impl is what makes Rust recognize T as generic rather than a concrete type name.

section:: generics
%% id: 175e3dc2950fa424 %%

### How do you implement a method only for a specific concrete type of a generic struct?

Use the concrete type directly: impl Point<f32> { fn distance_from_origin(&self) -> f32 { ... } }  This method only exists on Point<f32> instances.

section:: generics
%% id: 7555813b58c5fbb2 %%

### What is a trait in Rust?

A collection of method signatures (and optionally default implementations) that define shared behavior. Any type that implements all the required methods has that behavior. Traits are similar to interfaces in other languages.

section:: traits
%% id: 322d9c0dff545f3e %%

### How do you define and implement a trait?

Define: pub trait Summary { fn summarize(&self) -> String; }  Implement: impl Summary for NewsArticle { fn summarize(&self) -> String { format!("{}", self.headline) } }

section:: traits
%% id: 8e6207544db143dc %%

### What is the orphan rule for trait implementations?

You can implement a trait on a type only if either the trait or the type is local to your crate. You cannot implement external traits on external types. This prevents two crates from both implementing the same trait for the same type.

section:: traits
%% id: a428e913589f97e0 %%

### What is a default trait implementation?

A method body provided inside the trait definition that types can use without overriding: pub trait Summary { fn summarize(&self) -> String { String::from("(Read more...)") } }  Types can still override it. Default implementations can call other methods in the same trait.

section:: traits
%% id: d5e09575e815ea6e %%

### What is impl Trait syntax for function parameters?

fn notify(item: &impl Summary) { ... }  A shorthand for a trait bound - the parameter accepts any type that implements Summary. Equivalent to the explicit fn notify<T: Summary>(item: &T).

section:: traits
%% id: 54ebf6cb2f35f12b %%

### What is the difference between impl Trait and trait bound syntax?

impl Trait syntax is shorter but allows different concrete types for separate parameters. Trait bound syntax (fn f<T: Trait>(a: &T, b: &T)) constrains both parameters to be the same concrete type.

section:: traits
%% id: b59b07f37358085d %%

### How do you require a type to implement multiple traits as a bound?

Use the + syntax: fn notify(item: &(impl Summary + Display))  or with a generic: fn notify<T: Summary + Display>(item: &T)

section:: traits
%% id: f8e62c46ad792323 %%

### What is a where clause and when should you use it?

A where clause moves trait bounds after the function signature for readability: fn f<T, U>(t: &T, u: &U) -> i32 where T: Display + Clone, U: Clone + Debug, { ... }  Use when the signature becomes cluttered with inline bounds.

section:: traits
%% id: 8dc98d8ce9739584 %%

### What does -> impl Trait mean in a return type?

The function returns some type that implements the trait, without naming the concrete type. Callers can only use trait methods on the return value. Limitation: only one concrete type can be returned (if/else returning two types is not allowed).

section:: traits
%% id: df7cd84b7a362ea4 %%

### What is a blanket implementation?

An implementation of a trait for any type that satisfies another trait bound: impl<T: Display> ToString for T { ... }  This is how the standard library provides .to_string() on any type that implements Display.

section:: traits
%% id: 7c8454d5cd846de4 %%

### What is a lifetime in Rust?

A compile-time annotation describing how long a reference is valid. Every reference has a lifetime (usually inferred). Lifetime annotations describe relationships between the lifetimes of multiple references so the borrow checker can ensure references don't outlive the data they point to.

section:: lifetimes
%% id: c22a364fdb0be397 %%

### What is the syntax for a lifetime annotation?

Lifetime parameter names start with an apostrophe and are usually short and lowercase: 'a. They appear after & and before the type, with a space: &'a str, &'a mut i32. Declared in angle brackets like generic types: fn f<'a>(x: &'a str) -> &'a str.

section:: lifetimes
%% id: b5b619c583e3d6a3 %%

### What does the lifetime annotation fn longest<'a>(x: &'a str, y: &'a str) -> &'a str mean?

The returned reference will be valid as long as both x and y are valid - i.e., its lifetime is the smaller of the two input lifetimes. This is a constraint for the borrow checker, not a change to actual lifetimes.

section:: lifetimes
%% id: 75d0238c3d0f6e54 %%

### How do you annotate lifetimes on a struct that holds a reference?

Add the lifetime parameter after the struct name and annotate each reference field: struct Important<'a> { part: &'a str, }  The annotation means an instance of Important cannot outlive the reference in its part field.

section:: lifetimes
%% id: 1e129d136ab8276a %%

### What are the three lifetime elision rules?

1. Each reference parameter gets its own lifetime parameter. 2. If there is exactly one input lifetime, that lifetime is assigned to all output references. 3. If one of the parameters is &self or &mut self, the lifetime of self is assigned to all output references.

section:: lifetimes
%% id: cc1d5a4d5a4605b4 %%

### What is the 'static lifetime?

A lifetime that lasts for the entire duration of the program. All string literals have the 'static lifetime because their text is stored in the program binary. Avoid using 'static as a fix for lifetime errors - usually the real issue is a dangling reference or a lifetime mismatch.

section:: lifetimes
%% id: 9b05ff595038ebe1 %%
