i# Exceptions & Functional Java

## Topics
- Checked and unchecked exceptions
- `try`, `catch`, `finally`, `throw`, and `throws`
- Custom exception design
- `try-with-resources`
- `AutoCloseable`
- Lambda expressions
- Functional interfaces
- `Predicate`, `Function`, and `Consumer`
- Safe CSV line parser

## Exceptions

An exception is an event that interrupts the normal flow of a program.

### Checked Exceptions
- Checked by the compiler.
- Must be handled using `try-catch` or declared using `throws`.
- Examples: `IOException`, `FileNotFoundException`.

### Unchecked Exceptions
- Not enforced by the compiler.
- Subclasses of `RuntimeException`.
- Examples: `NullPointerException`, `ArithmeticException`, `NumberFormatException`.

## Exception Handling Keywords
- `try`: Contains code that may cause an exception.
- `catch`: Handles an exception.
- `finally`: Used for cleanup.
- `throw`: Explicitly throws an exception.
- `throws`: Declares exceptions a method may throw.

## Custom Exceptions

Custom exceptions allow us to define application-specific errors.

- Extend `Exception` to create a checked exception.
- Extend `RuntimeException` to create an unchecked exception.
- Use `super(message)` to pass an error message to the parent class.

## try-with-resources and AutoCloseable

- Automatically closes resources after the try block finishes.
- Prevents resource leaks.
- `AutoCloseable` provides the `close()` method.
- Useful for files, database connections, and other resources.

## Lambda Expressions

A lambda expression provides a shorter way to implement a functional interface.

Syntax:

`(parameters) -> expression`

Example:

`(a, b) -> a + b`


## Safe CSV Line Parser

Built a Java program to read and validate CSV employee records.

### Implementation
- Read CSV data using `BufferedReader`.
- Used try-with-resources to close the file automatically.
- Created a custom `InvalidCsvRowException`.
- Validated employee name, age, email, and column count.
- Used `Integer.parseInt()` to convert age.
- Handled invalid rows without stopping the entire program.
- Used nested `try-catch` blocks for row-level and file-level errors.

## Complexity Notes

Let N be the total input size and K be the length of one CSV row.

| Operation | Complexity |
|---|---:|
| Process entire CSV | O(N) |
| Split and validate one row | O(K) |
| Extra memory per row | O(K) |

## Terminal Output

<img src="images/Code-Output-08.jpg" width="600"></img>

