---
format: bookcards/1
type: book-chapter
book: the-rust-programming-language
chapter: 21
title: Final Project - Building a Multithreaded Web Server
deck: "The Rust Programming Language::Ch 21"
---

# Chapter 21: Final Project - Building a Multithreaded Web Server

## Pre-reading summary

### Overview

Chapter 21 applies a broad range of Rust concepts to build a working multithreaded web server from scratch. The project starts with a single-threaded TCP server and ends with a gracefully shutting-down thread pool implementation.

**TCP/HTTP basics:** The server binds a `TcpListener` to `127.0.0.1:7878` and iterates over incoming connections with `listener.incoming()`. Each `TcpStream` is passed to `handle_connection`, which wraps it in a `BufReader` to read the HTTP request line by line. HTTP requests follow the format `Method URI Version\r\n` followed by headers and a blank line. Responses follow `HTTP/1.1 Status Reason\r\nContent-Length: N\r\n\r\nBody`. The server reads the first request line, matches `"GET / HTTP/1.1"` to serve `hello.html` with a 200 response, and returns a 404 page for any other path.

**Thread pool design:** A single-threaded server cannot handle concurrent slow requests - a `/sleep` route that calls `thread::sleep(5s)` blocks all other requests. The fix is a thread pool with a fixed number of threads (`ThreadPool::new(4)`). The public API uses `pool.execute(closure)` matching the signature of `thread::spawn`, taking `F: FnOnce() + Send + 'static`.

**Worker/channel architecture:** The `ThreadPool` holds a `Vec<Worker>` and an `mpsc::Sender<Job>`. `Job` is a type alias for `Box<dyn FnOnce() + Send + 'static>`. Each `Worker` holds a `usize` id and a `thread::JoinHandle<()>`. The receiver is wrapped in `Arc<Mutex<mpsc::Receiver<Job>>>` so multiple workers can share it safely - `Arc` for shared ownership, `Mutex` for exclusive access. In its spawned thread, each `Worker` loops forever calling `receiver.lock().unwrap().recv().unwrap()` to block-wait for a job, then calls the job closure. The `execute` method boxes the closure and sends it down the channel.

**Why `loop` not `while let`:** Using `while let Ok(job) = receiver.lock().unwrap().recv()` holds the `MutexGuard` for the entire duration of the block including `job()`, preventing other workers from receiving jobs. The `let` binding form drops the guard immediately after receiving, before calling the job.

**Graceful shutdown:** Implementing `Drop` for `ThreadPool` calls `self.workers.drain(..)` which moves each `Worker` out of the vec, then calls `worker.thread.join().unwrap()`. But joining requires signaling workers to stop looping. The sender is changed to `Option<mpsc::Sender<Job>>`; `drop` calls `drop(self.sender.take())` first to close the channel. Workers match on the result of `recv()`: `Ok(job)` executes it, `Err(_)` breaks the loop. Dropping the sender closes the channel, causing all pending `recv()` calls to return `Err`, which causes each worker thread to exit cleanly. `join` can then complete successfully.

### Key Concepts

- `TcpListener::bind("127.0.0.1:7878")` - bind and listen for TCP connections
- `listener.incoming()` - iterator of `TcpStream` results
- `BufReader` wrapping `TcpStream` - read HTTP request lines
- HTTP request format: `Method URI Version\r\n` + headers + `\r\n`
- HTTP response format: `HTTP/1.1 STATUS\r\nContent-Length: N\r\n\r\nbody`
- `ThreadPool::new(size: usize)` - fixed thread pool; panics if size is 0
- `pool.execute(F: FnOnce() + Send + 'static)` - send a closure to a worker thread
- `type Job = Box<dyn FnOnce() + Send + 'static>` - type alias for queued work
- `Worker` struct: `id: usize`, `thread: thread::JoinHandle<()>`
- `Arc<Mutex<mpsc::Receiver<Job>>>` - shared ownership of channel receiver across workers
- Worker loop: `receiver.lock().unwrap().recv()` blocks until a job arrives
- `loop` + `let` binding drops `MutexGuard` before calling job (unlike `while let`)
- `impl Drop for ThreadPool` - join all worker threads on drop
- `self.workers.drain(..)` - moves workers out of vec to enable `join`
- `Option<mpsc::Sender<Job>>` + `sender.take()` - drop sender to signal shutdown
- Workers match `recv()` result: `Ok(job)` executes, `Err(_)` breaks and exits thread
- `listener.incoming().take(N)` - limit connections for graceful shutdown demo

### Prerequisites

- Chapter 16 (threads, `mpsc` channels, `Arc`, `Mutex`, `Send`/`Sync`)
- Chapter 13 (closures, `FnOnce`, iterators)
- Chapter 15 (`Box<T>`, smart pointers)
- Chapter 20 (type aliases)
- Basic networking concepts (TCP, HTTP request/response format)

### Learning Objectives

After reading this chapter, you will be able to:

- Write a TCP server using `TcpListener` and `TcpStream`
- Parse an HTTP request and write a valid HTTP response
- Explain why a single-threaded server cannot handle concurrent slow requests
- Design a thread pool with a fixed worker count and a job queue
- Implement `ThreadPool` with `Worker` structs, an `mpsc` channel, and `Arc<Mutex<Receiver<Job>>>`
- Explain why workers use `loop` + `let` binding rather than `while let` to receive jobs
- Implement `Drop` for `ThreadPool` using `drain`, `take`, and `join`
- Signal worker threads to shut down by dropping the channel sender
- Use `Vec::drain(..)` to move values out of a field in a `Drop` implementation

## Flashcards

### How do you bind a TCP listener and accept connections in Rust?

Use TcpListener::bind("127.0.0.1:7878").unwrap() to bind. Call listener.incoming() to get an iterator of Result<TcpStream, _> values. For each stream, call stream.unwrap() and pass it to a handler function. Each TcpStream represents one open connection.

section:: tcp-server
%% id: 99fd98cfd232fbf5 %%

### How do you read an HTTP request from a TcpStream?

Wrap the stream in BufReader::new(&stream). Call buf_reader.lines() to get an iterator of Result<String> lines. Collect lines with .map(|r| r.unwrap()) and .take_while(|line| !line.is_empty()) to stop at the blank line separating headers from the body. The first line is the request line: "GET / HTTP/1.1".

section:: tcp-server
%% id: 3df88455a53f2af1 %%

### What is the format of an HTTP response?

HTTP/1.1 STATUS_CODE REASON_PHRASE\r\nHeader: value\r\n\r\nBody. Example: "HTTP/1.1 200 OK\r\nContent-Length: 42\r\n\r\n<html>...". The double CRLF separates headers from the body. Content-Length must match the byte length of the body.

section:: tcp-server
%% id: 38cad1ba62d56d03 %%

### Why does a single-threaded web server fail to handle concurrent requests?

Because it processes requests sequentially. If one request calls thread::sleep(5s) to simulate slow work, the main thread blocks and cannot accept or process any other connection until the slow request finishes. Every other client waits the full 5 seconds even for instant requests.

section:: thread-pool
%% id: 6f248adf3a20a08e %%

### What is the public API design for ThreadPool?

ThreadPool::new(size: usize) creates a pool with size worker threads; it panics (assert!(size > 0)) if size is zero. pool.execute(closure) accepts any closure satisfying F: FnOnce() + Send + 'static, mirroring the signature of thread::spawn. This keeps the pool's internals hidden behind a simple two-method interface.

section:: thread-pool
%% id: 0823a0a972cc0276 %%

### What is a Worker in the thread pool design and why is it needed?

A Worker is an intermediate struct (id: usize, thread: thread::JoinHandle<()>) that separates thread creation from thread assignment. thread::spawn requires knowing what code to run immediately, but the pool needs threads to wait for jobs sent later. Worker::new spawns a thread with an empty-closure loop that blocks on a channel receiver, waiting for jobs.

section:: thread-pool
%% id: 8ed275087428a050 %%

### What is the Job type and how is it used?

type Job = Box<dyn FnOnce() + Send + 'static>; is a type alias for a heap-allocated closure. execute boxes the incoming closure into a Job and sends it down the mpsc channel to a waiting Worker. Using a type alias avoids repeating the long trait object type throughout the implementation.

section:: thread-pool
%% id: e0b31b0dd11e57da %%

### Why must the mpsc receiver be wrapped in Arc<Mutex<...>> in the thread pool?

mpsc channels are multiple-producer single-consumer, so only one receiver exists. Multiple Worker threads all need to receive from it. Arc provides shared ownership across threads; Mutex ensures only one Worker at a time can call recv() to dequeue a job, preventing data races. The type is Arc<Mutex<mpsc::Receiver<Job>>>.

section:: thread-pool
%% id: bae9741b2d1e0f99 %%

### Why does the Worker loop use `let job = receiver.lock().unwrap().recv().unwrap()` instead of `while let Ok(job) = receiver.lock().unwrap().recv()`?

With let, the MutexGuard returned by lock() is a temporary dropped at the end of the let statement - before job() is called. With while let, the temporary is kept alive for the entire block, meaning the lock is held while executing the job. This prevents other Workers from acquiring the lock and picking up new jobs concurrently, serializing all work through one thread.

section:: thread-pool
%% id: 4fed00baee96a58b %%

### How does ThreadPool implement graceful shutdown?

1. Change sender to Option<mpsc::Sender<Job>>. 2. In Drop::drop, call drop(self.sender.take()) to close the channel. 3. Drain workers with self.workers.drain(..) and call worker.thread.join().unwrap() on each. Closing the sender causes all Worker recv() calls to return Err(_), which the Worker loop matches to break, allowing each thread to exit so join() can complete.

section:: graceful-shutdown
%% id: 38b392f1c738874c %%

### Why use self.workers.drain(..) instead of iterating with &mut self.workers in the Drop implementation?

thread::JoinHandle::join takes ownership of self (consumes the handle). Iterating with &mut gives only mutable references, not owned values, so join cannot be called directly. drain(..) removes and yields owned Worker values from the vector, enabling join to take ownership of each thread handle.

section:: graceful-shutdown
%% id: 461a2b3ce29bda19 %%

### How do Worker threads know when to stop looping for new jobs?

They match on the Result returned by recv(). Ok(job) means a job arrived - execute it and continue looping. Err(_) means the sender was dropped and the channel is closed - break out of the loop. When ThreadPool::drop drops the sender, all Workers' recv() calls return Err, and each thread exits its loop and finishes.

section:: graceful-shutdown
%% id: 8b25a79d90f7048d %%

### How do you limit a server to accept only N connections for testing graceful shutdown?

Call listener.incoming().take(N) - the take iterator adapter from the Iterator trait limits iteration to the first N items. After N connections, the for loop ends, the ThreadPool goes out of scope, Drop runs, and the server shuts down cleanly.

section:: graceful-shutdown
%% id: ad4cd3fc06053297 %%

### What is compiler-driven development and how was it applied in this chapter?

Compiler-driven development means writing the desired API first (even if it doesn't compile), reading the compiler errors, and letting them guide the implementation step by step. In this chapter, ThreadPool::execute was written with the correct signature first; compiler errors then revealed what fields and types were needed, leading organically to Worker, Arc<Mutex<Receiver<Job>>>, and the channel design.

section:: thread-pool
%% id: 1b146d1abb7f847e %%

### What is the purpose of Vec::with_capacity vs Vec::new when building the worker vector?

Vec::with_capacity(size) preallocates memory for exactly size elements upfront, avoiding reallocations as workers are pushed in the loop. Vec::new starts with zero capacity and resizes as elements are added. Because the final size is known (it equals the thread pool size), with_capacity is slightly more efficient.

section:: thread-pool
%% id: 6519c19c32f46bde %%
