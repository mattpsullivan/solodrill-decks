---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 18
title: Object-Oriented Programming Features
deck: "The Rust Programming Language::Ch 18"
---

# Chapter 18: Object-Oriented Programming Features

## Pre-reading summary

### Overview

Chapter 18 examines how Rust relates to object-oriented programming (OOP) and how to apply OOP patterns idiomatically in Rust. The chapter covers three OOP characteristics - objects, encapsulation, and inheritance - then focuses on trait objects as Rust's alternative to inheritance-based polymorphism, and finally implements the state design pattern in two ways to illustrate the trade-offs.

**OOP characteristics in Rust:** By the Gang of Four definition, Rust is object oriented: structs and enums hold data, and `impl` blocks provide methods. Rust supports encapsulation via the `pub` keyword - fields and methods are private by default, and only the public API is exposed. Rust does not support inheritance; instead it uses default trait method implementations for code reuse and trait objects for polymorphism.

**Trait objects:** A trait object (`&dyn Trait` or `Box<dyn Trait>`) points to both a value implementing a trait and a vtable for that trait's methods. This enables runtime polymorphism over an open set of types - unlike generics, which are monomorphized at compile time (static dispatch) and restricted to one concrete type per instantiation. Trait objects use dynamic dispatch: the runtime looks up the correct method in the vtable, incurring a small overhead and preventing some inlining. The canonical example is `Vec<Box<dyn Draw>>`, which can hold any mix of types implementing `Draw`. Types that don't implement the required trait are rejected at compile time.

**Static vs. dynamic dispatch:** Generics with trait bounds (`Screen<T: Draw>`) monomorphize - the compiler generates a concrete implementation for each type used - giving maximum performance but requiring a homogeneous collection. Trait objects (`Vec<Box<dyn Draw>>`) allow heterogeneous collections at the cost of a vtable lookup per call.

**The state pattern (OOP style):** The chapter builds a blog post workflow (`Draft` → `PendingReview` → `Published`) using a `State` trait with `request_review` and `approve` methods. The `Post` struct holds a `state: Option<Box<dyn State>>`. Transitioning state uses `Option::take` to move ownership out of the field and replace it with the new state. The `content` method delegates to the state object, returning `""` unless published. Advantage: rules are localized in state structs; adding a new state only requires adding a new struct. Disadvantage: state structs are coupled to each other; some logic is duplicated; default method implementations on trait objects are limited by dyn compatibility.

**The state pattern (Rust-idiomatic style):** States become distinct types - `DraftPost`, `PendingReviewPost`, and `Post`. State transitions are type-consuming transformations: `DraftPost::request_review(self) -> PendingReviewPost`, `PendingReviewPost::approve(self) -> Post`. Only `Post` has a `content` method. The type system makes invalid states unrepresentable - attempting to call `content` on a draft is a compile error. This trades runtime encapsulation for compile-time guarantees.

### Key Concepts

- Rust supports encapsulation via `pub`; structs/enums provide data + behavior like OOP objects
- Rust has no struct inheritance; uses default trait methods for code reuse
- Polymorphism in Rust: generics (bounded parametric) or trait objects (dynamic dispatch)
- Trait object: `Box<dyn Trait>` or `&dyn Trait` - pointer + vtable for runtime dispatch
- `Vec<Box<dyn Draw>>` - heterogeneous collection of trait objects
- Static dispatch (generics): monomorphized, no runtime cost, homogeneous collections
- Dynamic dispatch (trait objects): vtable lookup, heterogeneous collections, runtime flexibility
- State pattern (OOP): `Option<Box<dyn State>>` field; `Option::take` to swap state; state objects own transition logic
- State pattern (type-encoded): each state is a different type; transitions consume `self` and return a new type; invalid states are compile errors
- `self: Box<Self>` method receiver - only valid when called on a boxed value; takes ownership of the box

### Prerequisites

- Chapter 10 (traits, generics, trait bounds)
- Chapter 15 (smart pointers, `Box<T>`)
- Chapter 6 (enums, `Option`)
- Chapter 7 (`pub` and encapsulation)

### Learning Objectives

After reading this chapter, you will be able to:

- Explain which OOP characteristics Rust supports and which it doesn't, and why
- Define a trait and use `Box<dyn Trait>` to create a heterogeneous collection
- Explain the difference between static dispatch (generics) and dynamic dispatch (trait objects) and when to prefer each
- Implement the OOP state pattern in Rust using `Box<dyn State>` and `Option::take`
- Re-implement the same state machine by encoding states as types, making invalid states compile errors
- Compare the trade-offs between the two approaches and choose appropriately

## Flashcards

### Does Rust meet the Gang of Four definition of object oriented?

Yes. The Gang of Four defines OOP as programs made of objects that package data and procedures (methods). In Rust, structs and enums hold data, and impl blocks provide methods on them. By that definition, Rust is object oriented, even though it uses different terminology.

section:: oop-characteristics
%% id: a139f98b0ff9fe5a %%

### How does Rust implement encapsulation?

Using the pub keyword. All items (fields, methods, functions, modules) are private by default. Marking items pub exposes them as the public API while keeping implementation details private. External code can only interact with a type through its public methods, which is exactly what encapsulation requires.

section:: oop-characteristics
%% id: dd3567636f51308b %%

### Does Rust support inheritance, and what does it use instead?

Rust does not support struct inheritance - there is no way for a struct to inherit fields or method implementations from another struct. For code reuse, Rust uses default trait method implementations. For polymorphism (substituting types at runtime), Rust uses trait objects instead of subclass hierarchies.

section:: oop-characteristics
%% id: 6ca06cd75a7df70a %%

### What is a trait object and how do you create one?

A trait object combines a pointer to a value with a vtable for looking up that value's trait method implementations at runtime. Create one with &dyn Trait or Box<dyn Trait>: for example, Box<dyn Draw> can hold any type that implements Draw. The dyn keyword signals dynamic dispatch.

section:: trait-objects
%% id: 78770c658c40f15a %%

### What is the difference between using a generic type bound and a trait object for polymorphism?

Generics with trait bounds (fn run<T: Draw>(...)) use static dispatch: the compiler monomorphizes the code, generating a separate implementation per concrete type. This is fast but requires all elements to have the same type at compile time. Trait objects (Box<dyn Draw>) use dynamic dispatch: the runtime looks up the method via vtable, allowing heterogeneous collections but incurring a small overhead.

section:: trait-objects
%% id: f84ebe1beea89038 %%

### How do you create a heterogeneous collection of different types that all implement a trait?

Use a Vec of trait objects: Vec<Box<dyn Trait>>. Each element is boxed so it has a known size on the heap, and dyn Trait tells the compiler to use dynamic dispatch. Any type implementing Trait can be put in the vector. Types that don't implement Trait are rejected at compile time.

section:: trait-objects
%% id: f92d4d884e299c79 %%

### What runtime cost does dynamic dispatch via trait objects incur?

A vtable lookup on every method call - the runtime must follow a pointer to find the concrete method to call. This prevents the compiler from inlining the call and some other optimizations. The tradeoff is flexibility: a trait object can hold any type implementing the trait, including types unknown at compile time.

section:: trait-objects
%% id: 599bf2bf781046cf %%

### What is the state pattern and what problem does it solve?

The state pattern is an OOP design pattern where an object's behavior changes based on internal state, represented by state objects. Each state object is responsible for its own behavior and for governing transitions to other states. The object holding the state delegates behavior to the current state object, so callers don't need to know about states.

section:: state-pattern
%% id: 7e4f06a12ef63c41 %%

### How is the state pattern implemented in Rust using trait objects?

Define a State trait with methods for each operation that varies by state (e.g., request_review, approve, content). Implement the State trait for each state struct (Draft, PendingReview, Published). The Post struct holds state: Option<Box<dyn State>>. Each method calls the corresponding method on the current state. Use Option::take to move ownership out of the field during transitions.

section:: state-pattern
%% id: f0a94bd8a9814c96 %%

### Why is Option<Box<dyn State>> used for the state field in Post instead of Box<dyn State>?

State transitions require taking ownership of the current state to transform it into a new state. Rust doesn't allow moving out of a field that's behind &mut self. Option::take() solves this: it takes the Some value out of the Option, leaving None in its place, giving owned access to the state so it can be consumed to produce a new state.

section:: state-pattern
%% id: ae6aec6f41823719 %%

### What does self: Box<Self> as a method receiver mean?

It means the method can only be called on a value of that type held inside a Box, and calling it takes ownership of the Box (consuming it). This is used in the State trait for transition methods like request_review(self: Box<Self>) -> Box<dyn State>, which consumes the current state and returns a new one.

section:: state-pattern
%% id: 510a00b9940d2434 %%

### What is the Rust-idiomatic alternative to the OOP state pattern?

Encode each state as a distinct type rather than a trait object. Post::new() returns a DraftPost. DraftPost::request_review(self) consumes the draft and returns a PendingReviewPost. PendingReviewPost::approve(self) consumes it and returns a Post. Only Post has a content() method. Invalid states are unrepresentable - the type system prevents calling content on a draft.

section:: state-pattern
%% id: e9511daaecaf56b9 %%

### What is the key advantage of encoding states as types instead of trait objects?

Compile-time enforcement of valid state transitions. With the type-encoded approach, invalid operations (like reading content of a draft post) produce compiler errors rather than runtime errors or unexpected empty strings. Bugs that would only surface in testing or production are caught before the program compiles.

section:: state-pattern
%% id: ac1237823c471860 %%

### What are the downsides of the OOP state pattern implementation in Rust?

State structs are coupled to each other (each must know the next state). Some logic is duplicated (e.g., request_review behaves identically on Draft and PendingReview for some methods). Default implementations on trait objects are limited by dyn compatibility rules (return type cannot be Self). Adding states in the middle of a chain requires updating adjacent states.

section:: state-pattern
%% id: c281a419ac8a724f %%

### When should you prefer trait objects over the type-encoded state approach?

When external code needs to extend the set of types (open extension), when the set of states is large and the state-as-type approach would require complex chained variable shadowing, or when the encapsulation of transitions inside the type itself (so callers don't see state changes) is more important than compile-time state guarantees.

section:: state-pattern
%% id: 67a5a4949487ff22 %%
