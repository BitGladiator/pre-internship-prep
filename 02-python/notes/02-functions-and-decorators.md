# Python Functions, Closures & Decorators

## 1. Topics Covered

### First-Class Functions
- Functions are treated as objects in Python.
- Functions can be stored in variables, passed as arguments, and returned from other functions.

### Lexical Closures
- A closure is an inner function that remembers variables from its enclosing function.
- Used to retain configuration values in parameterized decorators.

### `*args` and `**kwargs`
- `*args` collects multiple positional arguments into a tuple.
- `**kwargs` collects multiple keyword arguments into a dictionary.
- Useful when creating decorators that work with different functions.

### Decorators
- Decorators add extra functionality to existing functions without modifying their original code.
- `@decorator` syntax applies a decorator to a function.
- A wrapper function is commonly used to add extra behavior.

### Parameterized Decorators
- Accept configuration values before receiving the original function.
- Used to control decorator behavior.

### `functools.wraps`
- Preserves original function metadata, including its name and docstring.
- Helps maintain the identity of decorated functions.

## 2. Implementation Summary

Created `decorators.py` with two decorators:

**1. Timer Decorator (`@timer`)**
- Measures function execution time.
- Uses `time.time()` before and after execution.
- Prints the execution duration.
- Returns the original function's result.

**2. Retry Decorator (`@retry(max_attempts=3, backoff=2)`)**
- Retries a function when it raises an exception.
- Supports configurable maximum attempts.
- Uses exponential backoff: waiting time doubles after each failure.
- Re-raises the final exception if all attempts fail.

Both decorators use:
- `*args` and `**kwargs` to support different function arguments.
- `@wraps(func)` to preserve function metadata.

## 3. Complexity Notes

| Operation | Time Complexity |
|---|---|
| Function reference assignment | O(1) |
| Decorator wrapper overhead | O(1), excluding function work |
| Timer overhead | O(1) |
| Retry attempts | O(k), excluding function work and waiting |

Here, `k` represents the maximum number of attempts.

## 4. Terminal Output
<img src="images/Code-Output-02.jpg" width="600"></img>

## 5. Bugs Hit & Fixed

- Used `*args` and `**kwargs` to support functions with different arguments.
- Used `functools.wraps` to preserve original function metadata.
- Used exception handling to retry failed function calls.
- Re-raised the final exception instead of silently hiding failures.

## 6. Key Learnings

- Python functions are first-class objects.
- Closures remember variables from enclosing scopes.
- Decorators extend function behavior.
- Parameterized decorators use nested functions and closures.
- `functools.wraps` preserves function metadata.
- Exponential backoff increases the delay between retries.
