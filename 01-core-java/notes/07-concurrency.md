# Concurrency Fundamentals

## Topics
- Process and Thread basics
- Creating threads in Java
- Thread vs Runnable
- Thread lifecycle
- `start()` vs `run()`
- `sleep()` and `join()`
- Race conditions
- `synchronized` keyword
- ExecutorService basics
- Bank Account Thread Safety Demo

## Process and Thread

- A Process is a running program.
- A Thread is a unit of execution inside a process.
- Multiple threads can execute tasks concurrently.
- Threads in the same process share memory.

## Creating Threads

Java provides two common ways to create threads:

- Extend the `Thread` class.
- Implement the `Runnable` interface.

`Runnable` is generally preferred because it separates the task from the thread.

### start() vs run()

- `start()` starts a new thread of execution.
- `run()` called directly behaves like a normal method call.

## Thread Lifecycle

Important thread states:
- NEW – Thread object created.
- RUNNABLE – Ready or running.
- BLOCKED – Waiting to acquire a lock.
- WAITING – Waiting for another thread or action.
- TIMED_WAITING – Waiting for a specified time.
- TERMINATED – Execution completed.

## Thread Methods

- `sleep()` – Pauses the current thread for some time.
- `join()` – Makes the current thread wait for another thread to finish.
- `currentThread()` – Returns the currently executing thread.
- `getName()` – Returns the thread name.

## Race Condition

A race condition occurs when multiple threads access shared data and interfere with each other.

Example: Two threads incrementing the same counter can produce an incorrect result.

## synchronized

The `synchronized` keyword protects shared data using a lock.

- Allows only one thread at a time to execute code protected by the same lock.
- Helps prevent race conditions.
- Can be used with methods or blocks.

## ExecutorService

ExecutorService manages thread execution using a thread pool.

Important methods:
- `newFixedThreadPool()` – Creates a pool with a fixed number of worker threads.
- `submit()` – Sends a task for execution.
- `shutdown()` – Stops accepting new tasks and allows submitted tasks to finish.
- `awaitTermination()` – Waits for task completion up to a specified time.

## Bank Account Thread Safety Demo

Created a Java program to demonstrate synchronization.

### Implementation
- Created `BankAccount.java` to store and manage the balance.
- Created `Main.java` to start two withdrawal threads.
- Used two threads to withdraw money from the same account.
- Used `synchronized` to protect the withdrawal method.
- Used `join()` to wait for both threads.
- Checked the final account balance.

Expected result:
- Initial balance: 1000
- First successful withdrawal: 700
- Second withdrawal: Rejected due to insufficient balance
- Remaining balance: 300

## Complexity Notes

| Operation | Complexity |
|---|---:|
| Thread creation | Depends on system resources |
| Counter increment | O(1) |
| Synchronized increment | O(1) work, excluding lock waiting |
| Bank withdrawal | O(1) |
| Executor task submission | Depends on executor and queue |

## Terminal Output

<img src="images/Code-Output-10.jpg" width="600"></img>

