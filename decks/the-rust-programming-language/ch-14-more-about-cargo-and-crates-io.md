---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 14
title: More About Cargo and Crates.io
deck: "The Rust Programming Language::Ch 14"
---

# Chapter 14: More About Cargo and Crates.io

## Pre-reading summary

### Overview

Chapter 14 covers advanced Cargo features for customizing builds, publishing libraries, managing multi-crate projects, and extending the toolchain.

**Release profiles:** Cargo has two predefined profiles: `dev` (used by `cargo build`) and `release` (used by `cargo build --release`). Each has independent settings. The key setting is `opt-level` (0–3): `dev` defaults to 0 for fast compilation; `release` defaults to 3 for fast execution. Override any setting in `Cargo.toml` under `[profile.dev]` or `[profile.release]`.

**Documentation comments:** Use `///` (three slashes) to write doc comments that generate HTML documentation. They support Markdown and appear just before the item they document. Run `cargo doc` to generate, or `cargo doc --open` to also open the result in a browser. Common doc sections: Examples, Panics, Errors, Safety. Code examples in doc comments are run as tests by `cargo test` - keeping docs and code in sync. The `//!` comment style documents the *containing* item (the crate or module itself) rather than the item that follows; place these at the top of `src/lib.rs` to describe the crate as a whole.

**Re-exporting with `pub use`:** Internal module structure is often deeper than what's convenient for users. `pub use` re-exports items at a different path without changing the internal organization. For example, `pub use self::kinds::PrimaryColor;` at the crate root makes `PrimaryColor` available as `crate::PrimaryColor` instead of `crate::kinds::PrimaryColor`. Re-exports appear prominently in the generated documentation.

**Publishing to crates.io:** Create an account at crates.io (GitHub login), get an API token, and run `cargo login`. Before publishing, add required metadata to `Cargo.toml`: `name` (globally unique, first-come first-served), `description`, `license` (SPDX identifier, e.g., `"MIT OR Apache-2.0"`), `version`. Publishing with `cargo publish` is permanent - versions cannot be overwritten or deleted. To prevent new projects from depending on a broken version without breaking existing ones, use `cargo yank --vers X.Y.Z` (reversible with `--undo`). A yank prevents new `Cargo.lock` entries but preserves existing ones.

**Workspaces:** A workspace is a set of packages sharing one `Cargo.lock` and one `target/` directory. The root `Cargo.toml` has a `[workspace]` section listing members. Adding crates with `cargo new` inside a workspace automatically adds them to the members list. Dependencies between workspace crates must be explicit (`path = "../crate_name"`). External dependencies used by multiple crates in a workspace resolve to the same version (one `Cargo.lock`). Run tests and builds across the whole workspace from the root; use `-p crate_name` to target a specific crate.

**Installing binaries:** `cargo install crate_name` installs binary crates from crates.io to `~/.cargo/bin`. Only crates with binary targets can be installed this way.

**Custom Cargo commands:** Any binary named `cargo-something` in `$PATH` can be run as `cargo something` and appears in `cargo --list`.

### Key Concepts

- Release profiles: `dev` (opt-level 0) vs `release` (opt-level 3); override in `[profile.*]`
- `///` doc comments: Markdown, generate HTML, appear before the documented item
- `cargo doc --open` - build and open HTML documentation
- Doc comment sections: Examples, Panics, Errors, Safety
- Code examples in `///` are run as tests by `cargo test`
- `//!` - documents the containing item (crate/module); used at top of `src/lib.rs`
- `pub use` - re-export items at a more convenient path; appears in generated docs
- `cargo login` - store crates.io API token
- Required `Cargo.toml` fields for publishing: `name`, `description`, `license`, `version`
- `cargo publish` - permanent; versions cannot be overwritten or deleted
- `cargo yank --vers X.Y.Z` - deprecate a version; `--undo` to reverse
- Workspace: shared `Cargo.lock` and `target/`, root `[workspace]` with members list
- Workspace crates do not share dependencies automatically; each must declare its own
- `cargo run -p crate_name` / `cargo test -p crate_name` - target specific workspace member
- `cargo install` - install binary crates to `~/.cargo/bin`
- Custom commands: binary `cargo-foo` in `$PATH` → `cargo foo`

### Prerequisites

- Chapters 1–13 (basic Cargo usage, modules, `pub`, `use`)
- Understanding of package/crate/module hierarchy from Chapter 7

### Learning Objectives

After reading this chapter, you will be able to:

- Customize `opt-level` and other settings per release profile in `Cargo.toml`
- Write documentation comments with `///` and `//!` including Markdown sections
- Generate and browse API documentation with `cargo doc --open`
- Use `pub use` to create a user-friendly public API surface independent of internal structure
- Publish a crate to crates.io with correct metadata
- Yank a broken crate version without breaking dependent projects
- Set up a Cargo workspace with multiple related crates sharing a lock file
- Install binary crates from crates.io with `cargo install`
- Explain how custom Cargo subcommands work

## Flashcards

### What are the two main Cargo release profiles and when is each used?

dev - used by cargo build; optimized for fast compilation (opt-level = 0, debug info included). release - used by cargo build --release; optimized for fast execution (opt-level = 3). Each profile is configured independently.

section:: release-profiles
%% id: cdd283e701fbb474 %%

### How do you customize a Cargo release profile setting?

Add a [profile.dev] or [profile.release] section to Cargo.toml and set the desired key. Example: [profile.dev] opt-level = 1  This overrides the default value for that profile without affecting others.

section:: release-profiles
%% id: a804a46e2d533454 %%

### What does opt-level control and what are its values?

opt-level sets the number of compiler optimizations applied (0–3). 0 = no optimization (fastest compile, slowest runtime - default for dev). 3 = maximum optimization (slowest compile, fastest runtime - default for release).

section:: release-profiles
%% id: 18991672b4f67d18 %%

### What is a documentation comment in Rust and how does it differ from a regular comment?

Documentation comments use /// (three slashes) and support Markdown formatting. They generate HTML documentation for public API items when cargo doc is run. Regular // comments are not included in generated documentation.

section:: documentation
%% id: aef8c2ba6e7c7bbd %%

### How do you generate and view API documentation for your crate?

cargo doc generates HTML documentation in the target/doc directory. cargo doc --open also opens the result in a web browser. It includes docs for your crate and all its dependencies.

section:: documentation
%% id: 309cfb9873c1a75d %%

### What code examples in documentation comments are also run as tests?

Any code block in a /// comment is compiled and run by cargo test as a doc-test. If the example panics or fails an assertion, the test fails. This keeps documentation examples in sync with actual behavior.

section:: documentation
%% id: c99d6e87ff62c506 %%

### What are the commonly used sections in Rust documentation comments?

Examples - shows how to call the function. Panics - describes when the function might panic. Errors - describes what errors may be returned if the function returns Result. Safety - explains invariants callers must uphold for unsafe functions.

section:: documentation
%% id: 2ef276a92c71fc04 %%

### What is the //! comment style and when should you use it?

//! documents the item that contains the comment rather than the item that follows. Use it at the top of src/lib.rs to write a description of the entire crate. It appears on the front page of the crate's generated documentation.

section:: documentation
%% id: 2f00f7dae97ea80b %%

### What is re-exporting with pub use and why is it useful?

pub use re-exports an item at a different (typically shorter) path without changing the internal structure. For example, pub use self::kinds::PrimaryColor; in the crate root lets users write use my_crate::PrimaryColor; instead of use my_crate::kinds::PrimaryColor;. Re-exports appear in the generated docs.

section:: publishing
%% id: d26fbeee4be715ef %%

### What metadata is required in Cargo.toml before publishing to crates.io?

name (must be globally unique on crates.io), description (a sentence or two), license (SPDX identifier, e.g., "MIT" or "MIT OR Apache-2.0"), and version. Without these, cargo publish returns an error.

section:: publishing
%% id: 8949d9da192f5a8e %%

### How do you authenticate with crates.io before publishing?

Run cargo login and paste your API token when prompted. Cargo stores the token in ~/.cargo/credentials.toml. Get the token from your crates.io account settings at https://crates.io/me.

section:: publishing
%% id: d3f67505761a1592 %%

### What does it mean that publishing to crates.io is permanent?

Once a version is published, it cannot be overwritten or deleted. The code stays on crates.io permanently so that projects depending on that version continue to build. You can publish new versions but cannot modify or remove existing ones.

section:: publishing
%% id: c479a6fea91354c7 %%

### What does cargo yank do and how is it different from deleting a crate version?

cargo yank --vers X.Y.Z prevents new projects from adding that version as a dependency, but existing projects that already have it in their Cargo.lock continue to work. It does not delete any code. Use cargo yank --vers X.Y.Z --undo to reverse a yank.

section:: publishing
%% id: 8606c3827390fef4 %%

### What is a Cargo workspace?

A set of related packages that share one Cargo.lock file and one target/ directory at the workspace root. The root Cargo.toml has a [workspace] section listing member package paths. Crates in a workspace can depend on each other via path dependencies.

section:: workspaces
%% id: 6072da3b4f0fefe2 %%

### How do you set up a Cargo workspace?

Create a directory with a Cargo.toml containing [workspace] resolver = "3". Run cargo new inside that directory to create member packages - they are automatically added to the members list. The workspace has one shared Cargo.lock and one shared target/ directory.

section:: workspaces
%% id: dae53e9d932ad6ec %%

### Do workspace crates automatically share each other's dependencies?

No. Each crate must list its own dependencies in its own Cargo.toml. However, because all crates share one Cargo.lock, Cargo ensures they all resolve to the same version of any shared external dependency - no duplicate downloads or conflicting versions.

section:: workspaces
%% id: b98e0cd9b1f16ebe %%

### How do you run tests or a binary for a specific crate in a workspace?

Use the -p flag: cargo test -p crate_name or cargo run -p crate_name. Running cargo test from the workspace root runs tests for all crates. Running cargo publish requires publishing each crate separately using -p.

section:: workspaces
%% id: e0e1f83f25cbcdec %%

### What does cargo install do and what can you install with it?

cargo install crate_name downloads and compiles a binary crate from crates.io and installs the resulting binary to ~/.cargo/bin. Only crates with binary targets (src/main.rs or declared binaries) can be installed this way.

section:: cargo-install
%% id: 66cc63d2f5939187 %%

### How do you create a custom Cargo subcommand?

Create an executable named cargo-something and place it in $PATH. You can then run it as cargo something. Custom subcommands appear in the output of cargo --list. This allows extending Cargo without modifying it.

section:: cargo-install
%% id: e53a5f25e9457710 %%
