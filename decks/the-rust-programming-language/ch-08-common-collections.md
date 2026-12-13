---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 8
title: Common Collections
deck: "The Rust Programming Language::Ch 08"
---

# Chapter 8: Common Collections

## Pre-reading summary

### Overview

Chapter 8 covers three of Rust's most commonly used standard library collections: vectors, strings, and hash maps. Unlike arrays and tuples, these collections are heap-allocated, meaning their sizes can grow or shrink at runtime.

**Vectors (`Vec<T>`)** store a variable number of values of the same type next to each other in memory. You create one with `Vec::new()` or the `vec!` macro. Elements can be added with `.push()`. You can read elements either by indexing (`&v[i]`, which panics on out-of-bounds) or with `.get(i)` (which returns `Option<&T>`, allowing graceful handling of missing indices). The borrow checker prevents holding an immutable reference to an element while also mutating the vector, because a push might reallocate the underlying buffer. Iteration is done with `for i in &v` (immutable) or `for i in &mut v` (mutable, using `*i` to dereference). To store mixed types in a vector, define an enum whose variants hold the different types - the enum variants all share the same enum type, satisfying the homogeneous constraint.

**Strings** are revisited in depth. Rust has one string type in the language core (`&str`), while `String` is a standard library type implemented as a wrapper around `Vec<u8>`. You create a `String` with `String::new()`, `"literal".to_string()`, or `String::from("literal")`. Appending is done with `.push_str(&str)` (borrows, does not take ownership) or `.push(char)`. Concatenation with `+` moves the left-hand operand and appends a reference to the right - the underlying `add` method takes `self` by value. The `format!` macro is preferred for combining multiple strings as it uses references and returns a `String`. Rust does not support indexing into strings with integers because strings are UTF-8 encoded and a byte index might not correspond to a character boundary. You can slice with a byte range, but this panics at runtime if the range splits a multi-byte character. The idiomatic way to iterate is `.chars()` for Unicode scalar values or `.bytes()` for raw bytes.

**Hash maps (`HashMap<K, V>`)** associate keys of type K with values of type V using a hashing function. They are not in the prelude, so you must `use std::collections::HashMap`. Create one with `HashMap::new()` and add entries with `.insert(key, value)`. Owned values (like `String`) are moved into the map; `Copy` types are copied. Read with `.get(&key)` which returns `Option<&V>`; use `.copied().unwrap_or(default)` to get a plain value. Iterate with `for (k, v) in &map`. Key update strategies: overwrite with `insert`; insert only if absent with `.entry(key).or_insert(value)`; update based on old value using the mutable reference returned by `or_insert`. The default hasher is SipHash, which is DoS-resistant; alternative hashers can be plugged in via the `BuildHasher` trait.

### Key Concepts

- `Vec<T>` - heap-allocated growable list of same-type values; `vec!` macro for literals
- `v.push(val)` - append; `&v[i]` - panic on out-of-bounds; `v.get(i)` - returns `Option<&T>`
- Cannot hold immutable reference to a vec element while mutating the vec (reallocation risk)
- Iterate with `for i in &v` or `for i in &mut v` (use `*i` to dereference)
- Use an enum to store multiple types in one vector
- `String` is a `Vec<u8>` wrapper; both `String` and `&str` are UTF-8 encoded
- Create: `String::new()`, `.to_string()`, `String::from()`
- Append: `.push_str(&str)` (borrows), `.push(char)`, `+` operator (moves left side), `format!` macro (borrows all)
- No integer indexing into `String` - byte indices may not be character boundaries
- Slice with byte ranges: `&s[0..4]` (panics if not on char boundary)
- Iterate characters: `.chars()`; iterate bytes: `.bytes()`
- `HashMap<K, V>` - key-value store; must `use std::collections::HashMap`
- `.insert(k, v)` moves owned values; `.get(&k)` returns `Option<&V>`
- `.entry(k).or_insert(v)` - insert only if key absent; returns `&mut V`
- Default hasher: SipHash (DoS-resistant); swappable via `BuildHasher`

### Prerequisites

- Chapters 1–7 (ownership, references, enums, generics syntax, the module system)
- Understanding of `Option<T>` from Chapter 6

### Learning Objectives

After reading this chapter, you will be able to:

- Create, populate, and iterate over `Vec<T>` values
- Explain why you cannot hold a reference to a vector element while mutating the vector
- Use an enum to store heterogeneous data in a single vector
- Create and manipulate `String` values using `push_str`, `push`, `+`, and `format!`
- Explain why Rust disallows integer indexing into strings and how to iterate correctly
- Create `HashMap<K, V>` values, insert and access entries, and iterate over them
- Use the `.entry().or_insert()` API for conditional insertion and update patterns

## Flashcards

### How do you create a new empty vector in Rust?

let v: Vec<i32> = Vec::new();  The type annotation is needed when no values are pushed yet. Alternatively, use the vec! macro with initial values: let v = vec![1, 2, 3];

section:: vectors
%% id: 382eafb684eb2f97 %%

### How do you add elements to a vector?

Call .push(value) on a mutable vector: let mut v = Vec::new(); v.push(5);

section:: vectors
%% id: db19a7df313c66ef %%

### What are the two ways to read elements from a vector, and how do they differ on out-of-bounds access?

Indexing: &v[i] - returns a reference; panics if the index is out of bounds. .get(i): returns Option<&T>; returns None if out of bounds (no panic). Use indexing when a missing element is a bug; use .get() when absence is expected.

section:: vectors
%% id: a594a42a44be61bd %%

### Why does Rust prevent you from holding an immutable reference to a vector element while also pushing to the vector?

Pushing may cause the vector to reallocate its buffer on the heap. If that happens, the old reference would point to freed memory. The borrow checker prevents this by disallowing a mutable borrow (&mut v for push) while an immutable reference to any element exists.

section:: vectors
%% id: aed465d7b6d28bca %%

### How do you iterate over a vector immutably and mutably?

Immutable: for i in &v { println!("{i}"); }  Mutable: for i in &mut v { *i += 50; }  Use the dereference operator * to modify the value through the mutable reference.

section:: vectors
%% id: f54bf5757558299e %%

### How do you store values of different types in a single vector?

Define an enum whose variants hold the different types. All variants share the same enum type, so the vector remains homogeneous. Use match to handle each variant when reading elements.

section:: vectors
%% id: d776085a906b18c0 %%

### When is a vector and all its elements dropped?

When the vector goes out of scope. The drop runs automatically at the closing brace, freeing both the vector's heap buffer and all contained values.

section:: vectors
%% id: 5af25a1f31e40c0a %%

### What is the relationship between String and Vec<u8> in Rust?

String is implemented as a wrapper around Vec<u8> with extra guarantees: the bytes must be valid UTF-8. Many Vec<T> operations (new, push, etc.) have analogues on String.

section:: strings
%% id: 8e017828e6086916 %%

### What are three ways to create a String from a string literal?

1. "literal".to_string() - available on any type implementing Display. 2. String::from("literal"). 3. String::new() for an empty string, then push_str.

section:: strings
%% id: ba7b24c19349ef1c %%

### What is the difference between push_str and push on String?

push_str(s: &str): appends a string slice; borrows, does not take ownership of its argument. push(c: char): appends a single character.

section:: strings
%% id: b6f0ea92ee396f47 %%

### How does the + operator work for String concatenation, and what are its ownership semantics?

s3 = s1 + &s2 calls an add method with signature fn add(self, s: &str) -> String. s1 is moved (consumed); s2 is borrowed. After this, s1 is no longer valid. Use format! to concatenate without consuming any operand.

section:: strings
%% id: 2e7f4c7e49047ee9 %%

### Why does Rust not support indexing into a String with an integer?

Strings are UTF-8 encoded; a byte index may fall in the middle of a multi-byte character, returning a meaningless partial value. Rust prevents this at compile time to avoid such bugs.

section:: strings
%% id: 50c3248c3f77dcd7 %%

### How do you iterate over the characters in a Rust string?

Use .chars() to iterate over Unicode scalar values (char type): for c in "hello".chars() { }  Use .bytes() to iterate over raw u8 bytes.

section:: strings
%% id: 1aa10622809a1308 %%

### What is the safe way to take a substring of a String?

Use a byte-range slice: &s[0..4]. The range must fall on valid UTF-8 character boundaries; otherwise the program panics at runtime. Prefer iterating with .chars() when working with multi-byte characters.

section:: strings
%% id: dc95bd388ed21ab6 %%

### How do you create a HashMap and insert values?

use std::collections::HashMap; let mut scores = HashMap::new(); scores.insert(String::from("Blue"), 10);  HashMap is not in the prelude.

section:: hash-maps
%% id: 0ee3ab60cd8a1c0a %%

### How do you get a value from a HashMap?

scores.get(&key) returns Option<&V>. To get an owned value with a default: scores.get(&key).copied().unwrap_or(0)

section:: hash-maps
%% id: f8cd8af025c99669 %%

### What happens to ownership when you insert a String key or value into a HashMap?

Owned values like String are moved into the hash map; the original variables are no longer valid. Types implementing Copy (like i32) are copied in. References can be inserted, but must live at least as long as the hash map.

section:: hash-maps
%% id: db5ad4caa488db83 %%

### How do you insert a value into a HashMap only if the key is not already present?

Use the entry API: scores.entry(String::from("Yellow")).or_insert(50);  or_insert returns a &mut V to the existing or newly inserted value.

section:: hash-maps
%% id: 3703ea40f1d39826 %%

### How do you update a HashMap value based on the old value?

Use entry().or_insert() to get a mutable reference, then dereference and modify it: let count = map.entry(word).or_insert(0); *count += 1;

section:: hash-maps
%% id: 98dadbf0b5f174e5 %%

### What hashing function does HashMap use by default and why?

SipHash - a cryptographically resistant hashing function that provides protection against denial-of-service (DoS) attacks targeting hash table collisions. It is not the fastest algorithm, but the security trade-off is worthwhile. Alternative hashers implementing BuildHasher can be substituted.

section:: hash-maps
%% id: 7621ebb48533dd84 %%
