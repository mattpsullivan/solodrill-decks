---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 16
title: Fearless Concurrency
deck: "The Rust Programming Language::Ch 16"
---

# Chapter 16: Fearless Concurrency

## Pre-reading summary

### Overview

Chapter 16 covers Rust's approach to concurrent programming. Rust's ownership and type systems catch many concurrency bugs at compile time rather than runtime - the chapter calls this "fearless concurrency." The chapter covers four topics: threads, message-passing channels, shared-state concurrency with mutexes, and the `Send`/`Sync` marker traits.

**Threads:** Rust uses a 1:1 threading model (one OS thread per language thread). Create threads with `thread::spawn(|| { ... })`, which takes a closure and returns a `JoinHandle<T>`. Calling `.join().unwrap()` on the handle blocks until the thread finishes. Where you place the `join` call matters: before or after other code determines whether threads run concurrently or sequentially. Use `move` closures with `thread::spawn` to transfer ownership of values from the spawning thread to the spawned thread - the compiler requires this when the closure references data that might not live long enough.

**Message-passing channels (`mpsc`):** Rust's standard library provides multi-producer, single-consumer channels via `std::sync::mpsc`. Create a channel with `mpsc::channel()` which returns a `(tx, rx)` tuple. Move `tx` (transmitter) into a spawned thread with a `move` closure; call `tx.send(value).unwrap()` to send. The `send` function takes ownership of the value - you cannot use it after sending. In the receiver thread, use `rx.recv()` (blocking) or `rx.try_recv()` (non-blocking, returns `Result` immediately). The receiver can also be treated as an iterator (`for msg in rx`) that yields values until the channel closes. Clone `tx` with `tx.clone()` to create multiple producers sending to the same receiver.

**Shared-state concurrency with `Mutex<T>`:** A mutex (mutual exclusion) allows only one thread to access data at a time. Call `m.lock().unwrap()` to acquire the lock; this returns a `MutexGuard<T>` smart pointer that implements `Deref` (so you can use `*guard` to access data) and `Drop` (the lock is released automatically when the guard goes out of scope). For multiple threads to share a `Mutex<T>`, wrap it in `Arc<T>` (atomic reference counting) - the thread-safe version of `Rc<T>`. The pattern is `Arc::new(Mutex::new(value))`, cloning the `Arc` before moving it into each thread.

**`Send` and `Sync` marker traits:** `Send` indicates that ownership of a type can be transferred between threads. `Sync` indicates that a type can be referenced from multiple threads concurrently (`T: Sync` iff `&T: Send`). Almost all types implement both; notable exceptions include `Rc<T>` (not `Send`, not `Sync`) and `RefCell<T>` (not `Sync`). `Arc<T>` and `Mutex<T>` are the thread-safe counterparts. Types composed entirely of `Send`/`Sync` types automatically implement those traits. Manually implementing them requires `unsafe` code.

### Key Concepts

- `thread::spawn(|| { ... })` - create a thread; returns `JoinHandle<T>`
- `handle.join().unwrap()` - block until the thread finishes
- `move` closures with threads - transfer ownership from spawning to spawned thread
- `mpsc::channel()` → `(tx, rx)` - multi-producer, single-consumer channel
- `tx.send(value)` - moves value into channel; returns `Result`
- `rx.recv()` - blocking receive; `rx.try_recv()` - non-blocking
- `for msg in rx` - iterate over received values until channel closes
- `tx.clone()` - create additional transmitters for multiple producers
- `Mutex<T>` - mutual exclusion; `m.lock().unwrap()` returns `MutexGuard<T>`
- `MutexGuard<T>` implements `Deref` and `Drop` - lock released automatically at end of scope
- `Rc<T>` is not thread-safe; use `Arc<T>` for thread-safe reference counting
- `Arc<Mutex<T>>` - standard pattern for shared mutable state across threads
- `Send` trait - type's ownership can move between threads
- `Sync` trait - type can be referenced from multiple threads (`T: Sync` iff `&T: Send`)
- `Rc<T>`, `RefCell<T>` - not `Send`/`Sync`; single-threaded only
- `Arc<T>`, `Mutex<T>` - implement `Send` and `Sync`; safe across threads
- Manually implementing `Send`/`Sync` requires `unsafe` code

### Prerequisites

- Chapters 1–15 (ownership, closures, smart pointers, `Rc<T>`, `RefCell<T>`)
- Chapter 13's `move` closures

### Learning Objectives

After reading this chapter, you will be able to:

- Spawn threads with `thread::spawn` and wait for them with `JoinHandle::join`
- Use `move` closures to transfer data ownership into a spawned thread
- Create an `mpsc` channel and send values between threads
- Iterate over channel messages using the receiver as an iterator
- Create multiple producers by cloning the transmitter
- Use `Mutex<T>` to guard shared data and explain why the lock releases automatically
- Wrap `Mutex<T>` in `Arc<T>` to share it across multiple threads
- Explain what the `Send` and `Sync` marker traits mean and which standard types implement them
- Explain why `Rc<T>` and `RefCell<T>` are not safe for concurrent use

## Flashcards

### How do you create a new thread in Rust?

Call thread::spawn(|| { ... }) passing a closure containing the code to run. It returns a JoinHandle<T>. The spawned thread may be shut down before it finishes if the main thread ends first.

section:: threads
%% id: d5dd75ff39fefbd5 %%

### What does JoinHandle::join() do?

Calling handle.join().unwrap() blocks the current thread until the thread represented by the handle finishes executing. Where you call join() matters: calling it before other code prevents those threads from running concurrently.

section:: threads
%% id: ca1b2f63918153c2 %%

### Why do closures passed to thread::spawn often need the move keyword?

The spawned thread might outlive the scope where the closure was created, so borrowing values from the outer scope is unsafe - the values might be dropped. The move keyword forces the closure to take ownership of the captured values, guaranteeing they are valid for the thread's lifetime.

section:: threads
%% id: ad4a1b0bf97cc852 %%

### What does mpsc stand for and what does mpsc::channel() return?

mpsc stands for multiple producer, single consumer. mpsc::channel() returns a tuple (tx, rx) where tx is the transmitter (sender) and rx is the receiver. Multiple transmitters can send to the same receiver, but only one receiver exists.

section:: channels
%% id: c67c96586602b004 %%

### How do you send a value through a channel and what happens to the value?

Call tx.send(value).unwrap(). The send function takes ownership of the value - it is moved into the channel. After calling send, you can no longer use the value in the sending thread. This prevents data races.

section:: channels
%% id: 60128626ce4f39ce %%

### What is the difference between rx.recv() and rx.try_recv()?

rx.recv() blocks the current thread until a value arrives, then returns Result<T, RecvError>. rx.try_recv() returns immediately with Ok(value) if a value is available or Err if not, allowing the thread to do other work while waiting.

section:: channels
%% id: 8caa75a43f468425 %%

### How do you receive multiple messages from a channel?

Treat the receiver as an iterator: for received in rx { ... }. The loop yields each value as it arrives and ends when the channel is closed (all transmitters are dropped). This is the idiomatic way to receive a stream of messages.

section:: channels
%% id: e2a065d0320df036 %%

### How do you create multiple producers (multiple transmitters) for one channel?

Clone the transmitter: let tx2 = tx.clone(). Each clone is an independent transmitter that can be moved into a separate thread. All clones send to the same receiver.

section:: channels
%% id: 66e4ce9a5287a1b8 %%

### What is a Mutex and what are its two rules?

Mutex (mutual exclusion) is a concurrency primitive that allows only one thread to access data at a time. Two rules: (1) you must acquire the lock before using the data; (2) you must release the lock when done. Rust enforces both automatically through the type system.

section:: mutex
%% id: c8b0e825f289fa02 %%

### How do you use Mutex<T> to access protected data?

Call m.lock().unwrap() to acquire the lock. This blocks until the lock is available and returns a MutexGuard<T> smart pointer. Use *guard or methods on it to access the data. When the MutexGuard goes out of scope, the lock is automatically released via its Drop implementation.

section:: mutex
%% id: aa578425012d66c7 %%

### Why does m.lock() return a Result and when might it return Err?

lock() returns Err if the thread that previously held the lock panicked while holding it. In that case the mutex is "poisoned" and Rust propagates an error to prevent other threads from accessing potentially corrupted data. unwrap() will panic in this case.

section:: mutex
%% id: bab0e3da17a14df4 %%

### Why can't you use Rc<T> to share a Mutex<T> across threads?

Rc<T> is not thread-safe: its reference count operations are not atomic, so concurrent increments/decrements from multiple threads could corrupt the count. Rust enforces this via the Send trait - Rc<T> does not implement Send, so the compiler rejects moving it into a thread::spawn closure.

section:: mutex
%% id: 1c4f488c6220ff5e %%

### What is Arc<T> and when should you use it instead of Rc<T>?

Arc<T> is atomically reference-counted - it uses atomic operations to update the count safely across threads. It has the same API as Rc<T>. Use Arc<T> whenever you need multiple ownership across threads. The "atomic" guarantee comes with a small performance cost, which is why Rc<T> exists for single-threaded use.

section:: mutex
%% id: f4d558035dd08d9c %%

### What is the standard pattern for sharing mutable state across multiple threads?

Arc<Mutex<T>>: wrap the data in a Mutex for exclusive mutable access, then wrap that in an Arc for shared ownership across threads. Clone the Arc before moving it into each thread. Each thread calls .lock() on the Mutex to access the data.

section:: mutex
%% id: c486ad8e5f699f18 %%

### What is the Send marker trait?

Send indicates that ownership of a value of the type can be transferred between threads. Almost all Rust types implement Send. Notable exceptions: Rc<T> (reference count is not atomic), raw pointers. A type composed entirely of Send types automatically implements Send.

section:: send-sync
%% id: 530f3d095cd131cc %%

### What is the Sync marker trait?

Sync indicates that a type can be safely referenced from multiple threads simultaneously. T implements Sync if and only if &T implements Send. Primitive types, Arc<T>, and Mutex<T> implement Sync. Rc<T> and RefCell<T> do not.

section:: send-sync
%% id: bc1235971581eaec %%

### Why doesn't RefCell<T> implement Sync?

RefCell<T> enforces borrowing rules at runtime using non-atomic operations. If two threads checked and modified the borrow count simultaneously, the count could be corrupted. Mutex<T> is the thread-safe alternative that implements Sync.

section:: send-sync
%% id: dbd0c942b4a5ed67 %%

### What happens if you try to implement Send or Sync manually?

Manually implementing Send or Sync requires unsafe code because you are bypassing the compiler's automatic checks. This is appropriate only when building new concurrency primitives whose thread-safety invariants you can guarantee manually. Incorrectly implementing them can cause data races.

section:: send-sync
%% id: 601c95643d157165 %%

### How is Mutex<T>/Arc<T> analogous to RefCell<T>/Rc<T>?

Both pairs separate interior mutability from multiple ownership. Rc<T>/RefCell<T> are the single-threaded versions: Rc<T> for multiple owners, RefCell<T> for interior mutability. Arc<T>/Mutex<T> are the thread-safe versions: Arc<T> for multiple owners with atomic reference counting, Mutex<T> for interior mutability with locking.

section:: mutex
%% id: 85047e4444ce9b7e %%

### What concurrency risk does Mutex<T> introduce that Rc<T>/RefCell<T> doesn't?

Deadlocks. A deadlock occurs when two threads each hold a lock that the other thread needs, and both threads wait forever. Rust's type system does not prevent deadlocks - they are a logic bug that requires careful design of locking order and use of strategies like lock ordering or timeout-based locking to avoid.

section:: mutex
%% id: a20ddd4c13aa9e20 %%
