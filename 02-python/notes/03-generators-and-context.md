# Generators & Context Managers


## Topics Covered

### 1. Generators and `yield`
- Generators produce values one at a time instead of storing all values in memory.
- `yield` returns a value and pauses the function.
- The function resumes from where it paused when the next value is requested.
- `next()` retrieves the next value from a generator.
- `StopIteration` occurs when a generator has no more values.

### 2. Lists vs Generator Expressions

| List | Generator |
|---|---|
| Uses `[]` | Uses `()` |
| Stores all values | Produces values when requested |
| Higher memory usage for large sequences | Lower memory usage for large sequences |
| Useful when values need repeated access | Useful for streaming data |

### 3. Context Managers
- Context managers manage resources such as files.
- The `with` statement automatically handles resource cleanup.
- `contextlib.contextmanager` allows creating custom context managers using generators.
- Code before `yield` runs when entering the context.
- Code after `yield` runs when leaving the context.
- `finally` ensures cleanup happens even when an exception occurs.

### 4. Memory Measurement
- Used Python's `tracemalloc` module to measure memory allocations.
- `tracemalloc.start()` starts memory tracking.
- `get_traced_memory()` returns current and peak memory.
- `tracemalloc.stop()` stops memory tracking.
- Memory values are converted from bytes to KB by dividing by 1024.

## Implementation Summary

Built a streaming large-log reader using generators and context managers.

**Main components:**
- `open_log_file()` – Opens and safely closes the log file.
- `read_logs()` – Reads the file one line at a time using `yield`.
- `read_errors()` – Filters and produces only lines containing `ERROR`.
- `compare_memory()` – Compares memory usage of a list and a generator expression.

**Key implementation:**
- Used `@contextmanager` to manage file resources.
- Used `yield` for lazy line-by-line processing.
- Chained generators to filter log entries without loading the entire file.
- Used `tracemalloc` to measure peak memory.

## Terminal Output
<img src="images/Code-Output-03.jpg" width="600"></img>

## Memory Benchmark

| Measurement | Result |
|---|---|
| List peak memory | Pending measurement |
| Generator peak memory | Pending measurement |

The generator is expected to use significantly less memory because it does not store all one million integers in a list.

## Bugs Hit & Fixed

- Ensured the log file closes using `finally`.
- Used generator expressions instead of creating large lists.
- Used `strip()` to remove newline characters from log entries.
- Used `tracemalloc` to measure Python memory allocations.

## Key Learnings

- Generators support lazy evaluation.
- `yield` allows functions to pause and resume.
- Generator expressions help reduce memory usage.
- Context managers make resource handling safer.
- `tracemalloc` helps compare Python memory allocations.



