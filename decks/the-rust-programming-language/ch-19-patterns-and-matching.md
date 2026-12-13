---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 19
title: Patterns and Matching
deck: "The Rust Programming Language::Ch 19"
---

# Chapter 19: Patterns and Matching

## Pre-reading summary

### Overview

Chapter 19 is a comprehensive reference for Rust's pattern syntax. Patterns describe the shape of data and are used to destructure and bind values in many contexts throughout the language. The chapter covers where patterns can appear, the distinction between refutable and irrefutable patterns, and the full range of pattern syntax.

**Where patterns are valid:** Patterns appear in more places than just `match` arms. Every `let` statement uses a pattern (`let PATTERN = EXPRESSION`). Function parameters are patterns - including destructuring patterns like `fn foo(&(x, y): &(i32, i32))`. `if let` and `else if let` chains allow combining multiple patterns with optional `else` blocks, without the exhaustiveness check that `match` enforces. `while let` loops continue as long as a pattern matches. `for` loops use a pattern for the iteration variable - `for (index, value) in v.iter().enumerate()` destructures each tuple produced by `enumerate`.

**Refutability:** Patterns are either irrefutable (always match any value - e.g., `x` in `let x = 5`) or refutable (can fail to match - e.g., `Some(x)` in `if let Some(x) = val`). Function parameters, `let` bindings, and `for` loops require irrefutable patterns. `if let` and `while let` accept both, though the compiler warns about irrefutable patterns in those positions. Using a refutable pattern in a `let` binding is a compile error; the fix is to use `if let` or `let...else` instead.

**Pattern syntax - the full catalog:**
- **Literals:** `1`, `'a'`, `true` - match exact values
- **Named variables:** irrefutable; bind any value to a name; shadow outer variables of the same name within the match scope
- **Multiple patterns:** `1 | 2 => ...` - the `|` (or) operator matches either pattern
- **Ranges:** `1..=5 => ...` or `'a'..='z' => ...` - only numeric and char ranges; compiler checks they are non-empty
- **Destructuring structs:** `let Point { x, y } = p;` or shorthand `let Point { x, y } = p;` (field shorthand). Mix literal values to test: `Point { x: 0, y } => ...`
- **Destructuring enums:** match variant syntax mirrors construction - unit variants matched literally, tuple variants with `(a, b)`, struct variants with `{ x, y }`; nesting works for nested enums
- **Destructuring tuples/structs together:** arbitrary nesting, e.g., `let ((feet, inches), Point { x, y }) = ((3, 10), Point { x: 3, y: -10 });`
- **Ignoring values:**
  - `_` - wildcard; matches anything, binds nothing; never generates unused-variable warnings
  - `_name` - binds the value (still moves if type is non-Copy) but suppresses unused warnings
  - `..` - ignore remaining fields in a struct (`Point { x, .. }`) or middle elements of a tuple; must be unambiguous (only once per tuple pattern)
- **Match guards:** extra `if` condition after a pattern in a `match` arm - `Some(x) if x % 2 == 0`. Guards can reference outer variables (solving the shadowing problem). The `|` operator's precedence means the guard applies to the entire `|` expression: `4 | 5 | 6 if y => ...` means `(4 | 5 | 6) if y`. Guards disable exhaustiveness checking.
- **`@` bindings:** `id @ 3..=7` - tests a value against a pattern and simultaneously binds it to a name. Useful when you need both to check a range and use the matched value in the arm body.

### Key Concepts

- Patterns appear in: `match` arms, `let`, `if let`, `while let`, `for`, function parameters
- `match` requires exhaustiveness; `if let` / `while let` do not
- Irrefutable patterns: always match (e.g., `x`, `(a, b)`); required by `let`, `for`, function params
- Refutable patterns: may fail to match (e.g., `Some(x)`); required by `if let`, `while let`
- `|` - or pattern: `1 | 2 | 3 => ...`
- `..=` - inclusive range pattern: `1..=5`, `'a'..='z'`
- Struct destructuring: `let Point { x, y } = p;` (field shorthand)
- Enum destructuring: mirrors construction syntax per variant kind
- `_` - wildcard; matches anything, binds nothing, does not move
- `_name` - binds and suppresses unused warning, but still moves ownership
- `..` - ignore remaining parts; unambiguous use only (once per tuple/struct pattern)
- Match guards: `Pattern if condition => ...`; guard applies to entire `|` expression
- `@` bindings: `variable @ pattern` - test and bind simultaneously

### Prerequisites

- Chapter 6 (enums, match expressions, Option/Result)
- Chapter 5 (structs)
- Chapter 4 (ownership, move semantics)

### Learning Objectives

After reading this chapter, you will be able to:

- List all the places in Rust where patterns are valid
- Distinguish between refutable and irrefutable patterns and know which contexts require which
- Use `if let`, `while let`, and `let...else` for refutable patterns
- Destructure structs, enums (all variant kinds), tuples, and nested combinations in patterns
- Use `_`, `_name`, and `..` to ignore values in patterns
- Write match guards to add extra conditions to a match arm
- Use `@` bindings to test a value against a pattern while also capturing it in a variable
- Use `|` for or-patterns and `..=` for range patterns

## Flashcards

### What are the six places in Rust where patterns can appear?

1. match arms (PATTERN => EXPRESSION). 2. if let / else if let expressions. 3. while let conditional loops. 4. for loops (the iteration variable is a pattern). 5. let statements (let PATTERN = EXPRESSION). 6. Function and closure parameters.

section:: where-patterns-appear
%% id: 96690ac5eca3aee0 %%

### What is an irrefutable pattern and what contexts require it?

An irrefutable pattern always matches for any possible value - it can never fail. Examples: a plain variable name x, or a tuple (a, b). Contexts that require irrefutable patterns: let bindings, for loops, and function parameters. These contexts have no way to handle a non-match.

section:: refutability
%% id: b2d4497ae7bdad9b %%

### What is a refutable pattern and which contexts accept it?

A refutable pattern can fail to match for some values. Example: Some(x) fails when the value is None. Contexts that accept refutable patterns: if let, while let, and the let...else construct. match arms accept both, but all arms together must be exhaustive.

section:: refutability
%% id: c545d9930983bb1e %%

### What happens if you use a refutable pattern in a let binding?

The compiler produces an error: "refutable pattern in local binding." For example, let Some(x) = some_option_value; won't compile because it doesn't handle None. The fix is to use if let Some(x) = some_option_value { ... } or let Some(x) = some_option_value else { return; };

section:: refutability
%% id: 39f4b448ad883d8e %%

### How do you match multiple alternatives in a single match arm?

Use the | (or) operator between patterns: 1 | 2 => println!("one or two"). This matches if the value equals either 1 or 2. The | operator can also be combined with match guards, and the guard applies to the entire | expression: (4 | 5 | 6) if condition => ...

section:: pattern-syntax
%% id: 9c48c35a66bcfd8d %%

### How do you match a range of values in a pattern?

Use the ..= inclusive range syntax: 1..=5 => println!("one through five"). Ranges in patterns are only allowed for numeric types and char. The compiler verifies at compile time that the range is non-empty.

section:: pattern-syntax
%% id: 7acb2f17f6b19f3f %%

### How do you destructure a struct in a pattern?

Use the struct name followed by curly braces listing field patterns: let Point { x: a, y: b } = p; binds x to a and y to b. Shorthand: let Point { x, y } = p; creates variables named x and y matching the field names. Mix literals to test: Point { x: 0, y } => ... matches only when x is 0.

section:: pattern-syntax
%% id: 4d7a4c4e69a8619c %%

### How do you destructure enum variants with different data shapes?

Match the construction syntax of each variant: unit variants match as plain names (Message::Quit => ...). Tuple-like variants use parentheses (Message::Write(text) => ...). Struct-like variants use curly braces (Message::Move { x, y } => ...). Nested enums work by nesting patterns: Message::ChangeColor(Color::Rgb(r, g, b)) => ...

section:: pattern-syntax
%% id: 0639b9c50398ec03 %%

### What is the difference between _ and a variable name starting with _ in a pattern?

_ is a wildcard that matches any value but never binds it - it doesn't move ownership. A name starting with _ (e.g., _x) does bind the value to that name, suppressing the unused-variable warning. Crucially, _x still moves ownership if the type is not Copy, whereas _ never does.

section:: pattern-syntax
%% id: f189ffd3efe86352 %%

### What does the .. pattern do and what restriction applies to its use?

.. ignores all remaining parts of a value not explicitly named. In structs: Point { x, .. } ignores y and z. In tuples: (first, .., last) ignores middle elements. Restriction: .. can only appear once per tuple pattern and must be unambiguous - (.., second, ..) is a compile error because Rust cannot determine which values to skip.

section:: pattern-syntax
%% id: 79752017167cf34c %%

### What is a match guard and how does it interact with the | or-operator?

A match guard is an extra if condition after a pattern: Some(x) if x % 2 == 0 => .... The arm only fires if both the pattern matches and the condition is true. When combined with |, the guard applies to the entire or-expression: 4 | 5 | 6 if y means (4 | 5 | 6) if y, not 4 | 5 | (6 if y). Match guards disable exhaustiveness checking.

section:: pattern-syntax
%% id: 779c1f5d3292b5f7 %%

### What is the @ binding operator and when is it useful?

The @ operator lets you test a value against a pattern and simultaneously bind the matched value to a variable: id @ 3..=7 => .... This is useful when you need to both check a condition (is id in range 3..=7?) and use the actual value (id) in the arm body. Without @, a range pattern doesn't give you a variable holding the matched value.

section:: pattern-syntax
%% id: da94b2e267d5f80a %%

### How does variable shadowing work in match expressions compared to if let?

In a match expression, a named variable in a pattern introduces a new binding that shadows any outer variable with the same name within that arm's scope. After the match, the outer variable is restored. In an if let expression, the same shadowing happens within the if block. This is why match guards are needed to compare against outer variables - specifying Some(y) in a pattern would shadow the outer y.

section:: pattern-syntax
%% id: fb753f243d15e3d5 %%

### How can you use patterns in for loops?

The variable after the for keyword is a pattern. for x in v iterates with x bound to each element. for (index, value) in v.iter().enumerate() destructures the (usize, &T) tuples that enumerate produces, binding each component to a separate name. Any irrefutable pattern is valid in a for loop.

section:: where-patterns-appear
%% id: 86e072739566f75d %%

### How can you use patterns in function parameters?

Function parameter positions accept irrefutable patterns, enabling destructuring directly in the signature. For example: fn print_coordinates(&(x, y): &(i32, i32)) { println!("{x}, {y}"); } This destructures the tuple reference passed as an argument, binding x and y to the components. Closure parameters work the same way.

section:: where-patterns-appear
%% id: 72a795e6241125fc %%
