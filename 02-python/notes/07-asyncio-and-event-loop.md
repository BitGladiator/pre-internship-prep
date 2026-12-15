# Asyncio & Event Loop Mechanics

## 1. Topics Covered

- **Synchronous Programming:** Tasks execute one after another.
- **Asynchronous Programming:** Tasks can make progress while other tasks are waiting.
- **async:** Defines an asynchronous coroutine function.
- **await:** Suspends a coroutine until an awaitable operation completes.
- **Event Loop:** Coordinates and schedules asynchronous tasks.
- **Coroutines:** Asynchronous computations created by calling `async def` functions.
- **Tasks:** Scheduled coroutines managed by the event loop.
- **asyncio.gather():** Runs multiple awaitables concurrently and collects their results.
- **asyncio.create_task():** Schedules a coroutine as a task.
- **Error Handling:** Handles exceptions raised during asynchronous execution.

## 2. Implementation

Created `async_fetcher.py`.

Implemented the following features:

- Fetch user information from JSONPlaceholder.
- Use `aiohttp` for asynchronous HTTP requests.
- Create a shared `ClientSession`.
- Fetch five users concurrently.
- Handle HTTP and timeout errors.
- Collect results using `asyncio.gather()`.
- Count successfully fetched users.

## 3. Important Functions

| Function                  | Purpose                                              |
| ------------------------- | ---------------------------------------------------- |
| `async def`               | Defines a coroutine function                         |
| `await`                   | Waits asynchronously for an operation                |
| `asyncio.run()`           | Runs the main coroutine                              |
| `asyncio.sleep()`         | Suspends a coroutine without blocking the event loop |
| `asyncio.gather()`        | Runs multiple awaitables concurrently                |
| `asyncio.create_task()`   | Schedules a coroutine                                |
| `aiohttp.ClientSession()` | Manages asynchronous HTTP connections                |
| `response.json()`         | Reads and parses JSON asynchronously                 |

## 4. Synchronous vs Asynchronous

| Synchronous                                  | Asynchronous                               |
| -------------------------------------------- | ------------------------------------------ |
| Tasks execute sequentially                   | Tasks can overlap while waiting            |
| Blocking operations stop the current thread  | Awaitable operations suspend the coroutine |
| Suitable for straightforward sequential work | Useful for I/O-bound concurrent work       |

Example:

- Three synchronous tasks taking 3, 2, and 1 seconds take approximately 6 seconds.
- Three asynchronous tasks with corresponding waits can finish in approximately 3 seconds.

## 5. Project Behavior

- Five API requests are scheduled concurrently.
- User details are displayed as responses arrive.
- Failed requests are handled with exception handling.
- Successful responses are collected.
- The total number of successful users is displayed.

<img src="images/Code-Output-08.jpg" width="600"></img>

## 6. Complexity Analysis

| Operation               | Time Complexity                   |
| ----------------------- | --------------------------------- |
| Schedule n tasks        | O(n)                              |
| Collect n results       | O(n)                              |
| Concurrent waiting time | Approximately the slowest request |

Actual execution time depends on network latency, server response time, and connection limits.

## 7. Key Learnings

- Asynchronous programming is useful for I/O-bound operations.
- `async` defines coroutine functions and `await` suspends them.
- The event loop coordinates asynchronous execution.
- Coroutines and tasks are related but different.
- `asyncio.gather()` helps execute multiple awaitables concurrently.
- `asyncio.create_task()` schedules coroutines individually.
- `time.sleep()` blocks the event loop; use `asyncio.sleep()` instead.
- Asyncio provides concurrency, not automatic CPU parallelism.
- `aiohttp` supports asynchronous HTTP communication.




