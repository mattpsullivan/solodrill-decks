---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 17
title: Fundamentals of Asynchronous Programming
deck: "The Rust Programming Language::Ch 17"
---

# Chapter 17: Fundamentals of Asynchronous Programming

## Pre-reading summary

### Overview

Chapter 17 introduces Rust's async/await model for concurrent programming. The chapter distinguishes between parallelism (multiple things happening simultaneously on multiple CPUs) and concurrency (multiple tasks making progress by interleaving on fewer CPUs). Async is best suited for I/O-bound work; threads are best for CPU-bound work; and both can be combined freely.

**Futures and async/await:** A future is a value representing work that may not be complete yet. The `async` keyword on a function or block transforms it into something that returns a `Future`. `await` is a postfix operator (`expression.await`) that suspends the current task until the future is ready. Futures are lazy - they do nothing until polled. `main` cannot be `async`; use `trpl::block_on(async { ... })` to run async code from a synchronous entry point.

**Tasks and spawning:** `trpl::spawn_task(async { ... })` spawns an independent async task, analogous to `thread::spawn`. `trpl::join(fut1, fut2).await` runs two futures concurrently and waits for both. `trpl::select(fut1, fut2).await` races two futures and returns whichever completes first as `Either::Left` or `Either::Right`. `trpl::join!` is a macro variant that accepts any number of futures.

**Async channels:** `trpl::channel()` returns `(tx, mut rx)`. Use `rx.recv().await` to receive asynchronously, and the idiomatic `while let Some(value) = rx.recv().await { ... }` loop to consume a stream of messages. Clone `tx` to create multiple producers. Use `async move` blocks to transfer ownership of captured values into the async context.

**Yielding control:** Code between await points runs synchronously. A future that never awaits can starve other futures. Use `trpl::yield_now().await` to voluntarily hand control back to the runtime between CPU-bound steps, enabling interleaving without unnecessary delays.

**Composing async abstractions:** Futures compose naturally. A custom `timeout` function can be built by racing a user future against `trpl::sleep` with `trpl::select`, returning `Ok(output)` or `Err(duration)`.

**Streams:** A stream is an asynchronous iterator - a sequence of futures in order over time. Create streams with `trpl::stream_from_iter`. Use `trpl::StreamExt` to call `.next().await` in a `while let` loop. The `Stream` trait combines `Iterator`'s sequence model with `Future`'s polling model via `poll_next`.

**The Future trait internals:** `Future::poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>` is the core method. `Poll` is either `Ready(T)` or `Pending`. The runtime calls `poll` repeatedly; when the future returns `Pending`, the runtime parks it until it can make progress. `await` compiles to a poll loop that hands off control to the runtime.

**Pin and Unpin:** Async state machines may be self-referential (a variant holds a reference into itself), making them unsafe to move. `Pin<P>` guarantees the pointee will not move in memory. `Unpin` is a marker trait indicating a type is safe to move even when pinned (most types). To put futures into a `Vec` for `join_all`, use `pin!` to pin them and `Box<Pin<&mut dyn Future<Output = ()>>>` as the element type.

**Futures, tasks, and threads:** Futures are the most granular unit of concurrency. Tasks manage groups of futures; threads manage groups of tasks. Runtimes often use work-stealing to move tasks between threads. Use threads for parallelizable CPU work, async for concurrent I/O, and combine both freely.

### Key Concepts

- `async fn` / `async { }` - returns `impl Future`; lazy until awaited
- `expression.await` - postfix syntax; suspends current task until future is ready
- `trpl::block_on(async { ... })` - run async code from synchronous `main`
- `trpl::spawn_task` - spawn an independent async task (analogous to `thread::spawn`)
- `trpl::join(f1, f2).await` - run two futures concurrently, wait for both
- `trpl::join!(f1, f2, f3)` - macro variant for arbitrary number of futures
- `trpl::select(f1, f2).await` - race two futures; returns `Either::Left` or `Either::Right`
- `trpl::channel()` → `(tx, mut rx)` - async channel; `rx.recv().await` is non-blocking
- `while let Some(v) = rx.recv().await` - idiomatic async receive loop
- `async move { }` - transfer ownership of captured variables into the async block
- `trpl::yield_now().await` - yield control to runtime without sleeping
- Streams: async iterators; `trpl::stream_from_iter`; `use trpl::StreamExt` for `.next().await`
- `Future` trait: `poll(Pin<&mut Self>, &mut Context) -> Poll<Output>`
- `Poll::Ready(T)` / `Poll::Pending` - the two states a future can report
- `Pin<P>` - prevents the pointee from moving in memory; needed for self-referential futures
- `Unpin` - marker trait; most types implement it, meaning they are safe to move even when pinned
- `pin!` macro - pin a future on the stack; use when collecting futures into a `Vec` for `join_all`
- Threads for CPU-bound parallelism; async for I/O-bound concurrency; combine freely

### Prerequisites

- Chapter 16 (threads, channels, `Arc<Mutex<T>>`, `Send`/`Sync`)
- Chapter 13 (closures, iterators, lazy evaluation)
- Chapter 10 (traits and generics)

### Learning Objectives

After reading this chapter, you will be able to:

- Explain what a future is and why futures are lazy
- Write `async fn` and `async` blocks and await their results
- Use `trpl::block_on` to drive async code from a synchronous entry point
- Spawn independent async tasks with `trpl::spawn_task`
- Run futures concurrently with `trpl::join` and race them with `trpl::select`
- Send messages between async tasks using `trpl::channel` and `rx.recv().await`
- Use `async move` blocks to transfer ownership into an async context
- Yield control to the runtime with `trpl::yield_now` to avoid starving other futures
- Create and consume streams using `trpl::stream_from_iter` and `StreamExt::next`
- Explain how `Future::poll`, `Poll::Ready`, and `Poll::Pending` work together
- Explain why async state machines may be self-referential and why `Pin` is needed
- Use `pin!` to pin futures before collecting them into a `Vec` for `join_all`
- Choose between threads and async based on whether work is CPU-bound or I/O-bound

## Flashcards

### What is a future in Rust?

A future is a value that represents work which may not be complete yet. Futures implement the Future trait and are lazy - they do nothing until polled or awaited. An async fn or async block produces a future as its return value.

section:: futures
%% id: cd24e9e8d25d64ad %%

### What does the async keyword do to a function or block?

It transforms the function/block so that it returns an impl Future<Output = T> instead of T directly. The body does not execute immediately; it runs only when the future is polled (via .await or a runtime). An async fn page_title(...) -> Option<String> compiles to fn page_title(...) -> impl Future<Output = Option<String>>.

section:: futures
%% id: 78206a55c2ef1cc1 %%

### What is the .await syntax and where is it placed?

.await is a postfix operator placed after a future expression: some_future.await. It suspends the current async task until the future resolves, then evaluates to the future's output. It can only be used inside an async context.

section:: futures
%% id: 4b71bfc128cdb7e5 %%

### Why can't main be an async fn, and how do you run async code from main?

The Rust runtime doesn't know how to drive an async main - there is no outer executor to poll it. The workaround is to call trpl::block_on(async { ... }) inside a regular fn main(), which creates a runtime and runs the provided async block to completion.

section:: futures
%% id: 1e4bb4f8c7f53e9f %%

### What is the difference between concurrency and parallelism?

Parallelism means multiple operations literally happening at the same time on multiple CPU cores. Concurrency means multiple operations making progress by interleaving on fewer cores - the runtime switches between them. Async enables concurrency; threads can provide both. Async is best for I/O-bound work; threads are better for CPU-bound work.

section:: futures
%% id: 011f3e957ec6ba51 %%

### How do you run two futures concurrently and wait for both to finish?

Use trpl::join(fut1, fut2).await. Both futures run concurrently and the result is a tuple of their outputs. For more than two futures, use the trpl::join! macro, which accepts an arbitrary number of futures and awaits all of them.

section:: join-select
%% id: 50718796cf07511a %%

### What does trpl::select(fut1, fut2).await do?

It races two futures and returns as soon as either one completes, dropping the other. The return type is Either::Left(output1) if fut1 finished first or Either::Right(output2) if fut2 finished first. It is useful for implementing timeouts or taking whichever result arrives first.

section:: join-select
%% id: ae0ffecff370b2fb %%

### How do you spawn an independent async task?

Call trpl::spawn_task(async { ... }), analogous to thread::spawn. It returns a handle that can be awaited to get the task's output. The spawned task runs concurrently with the spawning code once the runtime has a chance to poll it.

section:: join-select
%% id: 1c31ba40d56f4cba %%

### How do async channels work in Rust?

trpl::channel() returns (tx, mut rx). Call tx.send(value).unwrap() to send (taking ownership of the value). Call rx.recv().await to receive asynchronously - it suspends the current task until a message is available without blocking the thread. When all senders are dropped, recv().await returns None.

section:: channels
%% id: 364259047e24f187 %%

### What is the idiomatic pattern for consuming all messages from an async channel receiver?

while let Some(value) = rx.recv().await { ... }. This loop awaits each message asynchronously and exits naturally when the channel closes (all transmitters dropped), because recv() returns None at that point.

section:: channels
%% id: 54e9b91119c8c314 %%

### What is an async move block and when is it needed?

An async move { } block transfers ownership of all captured variables from the surrounding scope into the async block, just as move closures do. It is needed when the captured values must outlive the scope where the block was created, for example when moving a tx into an async block so the sender is owned by that block.

section:: channels
%% id: 98efa71bd7abdaf0 %%

### Why can two send operations inside a single async block not interleave with receives in another task?

Code within a single async block runs sequentially between await points. Without an await between the two sends, both execute before the runtime can switch to the receiving task. To allow interleaving, the sends must be in separate async blocks (tasks) or have await points between them.

section:: channels
%% id: 0e2d4a52b06277ea %%

### What is trpl::yield_now() and when should you use it?

trpl::yield_now() returns a future that immediately yields control back to the runtime when awaited. Use trpl::yield_now().await between steps of CPU-bound work so that other futures can make progress. It is more precise than trpl::sleep because sleep timers have a minimum granularity.

section:: yielding
%% id: 6f59dbb6016a7e0e %%

### What is a stream in async Rust?

A stream is an asynchronous iterator - a sequence of values that become available over time. It combines the sequencing of Iterator with the readiness model of Future. Use trpl::stream_from_iter to turn an iterator into a stream, and use trpl::StreamExt to call .next().await in a while let loop.

section:: streams
%% id: 75a90efaa28bb4b6 %%

### Why must you bring trpl::StreamExt into scope to use .next() on a stream?

The next method is defined on the StreamExt extension trait, not on the Stream trait itself. StreamExt supplies higher-level async methods (next, map, filter, etc.) on top of the lower-level Stream::poll_next. Without use trpl::StreamExt; the compiler reports no method named next found.

section:: streams
%% id: cf27cc7fbfeaaedf %%

### What is the Future trait definition in Rust?

pub trait Future { type Output; fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>; } The associated type Output is what the future resolves to. The poll method is called by the runtime repeatedly; it returns Poll::Ready(value) when done or Poll::Pending when it needs more time.

section:: future-trait
%% id: 968174324a822a1f %%

### What do Poll::Ready and Poll::Pending mean?

Poll::Ready(T) means the future has completed and the value T is available. Poll::Pending means the future is not yet done; the runtime should park it and check again later (when the waker registered via Context signals it). The runtime calls poll in a loop and relies on these variants to know when to reschedule.

section:: future-trait
%% id: bb4c2403cd27ba4a %%

### Why does Future::poll take Pin<&mut Self> instead of &mut Self?

Async state machines compiled from async blocks can be self-referential - a variant may hold a reference into itself. Self-referential types are unsafe to move because moving them invalidates those internal references. Pin<&mut Self> guarantees the value will not be moved in memory, making it safe to hold self-references across await points.

section:: pin-unpin
%% id: 56d47366a0c2cb06 %%

### What is the Unpin marker trait?

Unpin indicates that a type is safe to move even when it is behind a Pin pointer - the Pin guarantee does not apply to it. Most types implement Unpin automatically. Futures produced by async blocks typically do not implement Unpin because they may be self-referential. Unpin only matters when working with Pin directly.

section:: pin-unpin
%% id: 66affb607e3a1998 %%

### How do you collect multiple futures into a Vec to pass to join_all?

Wrap each future with the pin! macro to pin it on the stack, then collect Pin<&mut dyn Future<Output = ()>> values into a Vec. The trait object type is Vec<Pin<&mut dyn Future<Output = ()>>>. Pinning is required because Box<dyn Future<Output = ()>> does not implement Unpin, so join_all cannot move the futures.

section:: pin-unpin
%% id: a9b4b127da2cf784 %%

### How do futures, tasks, and threads relate to each other?

Futures are the most granular concurrency unit. Tasks manage a group of futures and are scheduled by the async runtime. Threads are managed by the operating system and can hold multiple tasks. Runtimes often use work-stealing to move tasks across threads transparently. Use threads for CPU-bound parallelism and async tasks for I/O-bound concurrency; they can be combined freely in the same program.

section:: futures-tasks-threads
%% id: ea580d2328c32f62 %%
