# Streams API & Optional

## Topics
- Stream API basics
- Intermediate and terminal operations
- Lazy evaluation
- `filter()`, `map()`, and `flatMap()`
- `groupingBy()` and `partitioningBy()`
- Optional basics
- Avoiding `Optional.get()`
- Order Analytics Utility

## Stream API

A Stream is used to process data from collections such as Lists and Sets.

- Streams make data processing easier.
- They do not store data.
- They do not normally modify the original collection.
- A Stream can be used only once.

## Intermediate Operations

Intermediate operations process data and return another Stream.

Common operations:
- `filter()` – selects elements based on a condition.
- `map()` – transforms each element.
- `flatMap()` – converts nested data into a single Stream.
- `sorted()` – sorts elements.
- `distinct()` – removes duplicates.
- `limit()` – limits the number of elements.

## Terminal Operations

Terminal operations execute the Stream pipeline and produce a result.

Common operations:
- `toList()` – collects elements into a List.
- `collect()` – collects results.
- `forEach()` – performs an action on each element.
- `count()` – counts elements.
- `findFirst()` – returns the first element.
- `reduce()` – combines elements into one result.

## Lazy Evaluation

Intermediate operations are not executed immediately.

Stream processing starts when a terminal operation is called.

Example:

`filter()` alone does not process the elements. Calling `toList()` triggers execution.

## map() vs flatMap()

- `map()` transforms each element into another value.
- `flatMap()` converts nested collections into a single Stream.

Example:
- `map()` – converts names to uppercase.
- `flatMap()` – converts a List of Lists into one List.

## Collectors

### groupingBy()

Groups elements based on a common property.

Example: Group orders by category or customers by name.

### partitioningBy()

Divides elements into exactly two groups based on a condition:
- `true`
- `false`

Example: Separate high-value orders from regular orders.

## Optional

Optional represents a value that may or may not be present.

Important methods:
- `of()` – creates an Optional with a non-null value.
- `ofNullable()` – accepts a possibly null value.
- `empty()` – creates an empty Optional.
- `isPresent()` – checks whether a value exists.
- `orElse()` – provides a default value.
- `orElseGet()` – provides a lazily generated default value.
- `orElseThrow()` – throws an exception if empty.

Avoid calling `get()` without checking whether a value exists, because it can throw `NoSuchElementException`.

## Order Analytics Utility

Created a Java program to analyze customer orders using Streams.

### Implementation
- Created an `Order` class to store order details.
- Created an `OrderAnalytics` class for calculations.
- Created a `Main` class to run the program.
- Calculated revenue by category using `groupingBy()`.
- Calculated total revenue by customer.
- Found the top 3 customers using `sorted()` and `limit()`.

## Complexity Notes

Let N be the number of orders.

| Operation | Typical complexity |
|---|---:|
| Stream filtering | O(N) |
| Stream mapping | O(N) |
| Grouping orders | O(N) expected |
| Sorting customers | O(C log C) |
| Finding top customers using full sorting | O(C log C) |

Here, C is the number of unique customers.

## Terminal Output

<img src="images/Code-Output-09.jpg" width="600"></img>

