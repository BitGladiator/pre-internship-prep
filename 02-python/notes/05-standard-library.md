# Standard Library Essentials

## Topics Covered

### 1. pathlib
- Used `Path()` to create filesystem paths.
- Checked whether files exist using `.exists()`.
- Read and wrote files using `.read_text()` and `.write_text()`.
- Created directories using `.mkdir()`.
- Learned that `pathlib` provides a cleaner, cross-platform approach to filesystem operations.

### 2. Collections Module

**Counter**
- Counts occurrences of elements in an iterable.
- Used `.most_common()` to retrieve frequently occurring elements.

**defaultdict**
- Automatically creates default values for missing keys.
- Used `defaultdict(list)` to group employees by department.

**deque**
- Implements a double-ended queue.
- Used `append()`, `appendleft()`, `pop()`, and `popleft()`.
- Provides O(1) insertion and removal at both ends.

### 3. itertools
- `chain()`: Combines multiple iterables.
- `islice()`: Retrieves a selected portion of an iterable.
- `cycle()`: Repeats an iterable indefinitely.
- `combinations()`: Generates combinations of elements.

### 4. Logging
- Learned the five main logging levels:
  - DEBUG
  - INFO
  - WARNING
  - ERROR
  - CRITICAL
- Configured logging using `logging.basicConfig()`.
- Saved application logs to `app.log`.
- Used timestamps and log levels in the log format.

## Implementation – Employee Data Analyzer

Created a project containing:

- `employees.txt` – Employee names and departments.
- `analyzer.py` – Reads and analyzes employee records.
- `app.log` – Stores application events.

### Features Implemented
- Read employee records using `pathlib`.
- Count employees by department using `Counter`.
- Group employees using `defaultdict(list)`.
- Display the first three employees using `itertools.islice()`.
- Process tasks using `deque`.
- Record application events using `logging`.

## Terminal Output
<img src="images/Code-Output-05.jpg" width="600"></img>

## Time & Space Complexity

| Operation | Time Complexity |
|---|---|
| Read employee records | O(n) |
| Count departments | O(n) |
| Group employees | O(n) |
| Retrieve first three records | O(1) for fixed limit |
| Deque insertion/removal | O(1) per operation |
| Process n tasks | O(n) |

**Extra space:** O(n) for storing employee records and department groups.

## Key Learnings

- `pathlib` simplifies filesystem operations.
- `Counter` makes frequency counting easier.
- `defaultdict` simplifies grouping data.
- `deque` is efficient for queue operations.
- `itertools` provides memory-efficient iteration tools.
- Logging helps monitor and debug applications.
- The Standard Library provides many useful tools without installing external packages.

## Quiz Result

**Score: 5/5**

All five knowledge-check questions answered correctly.

## Bugs Hit & Fixed

- No execution issues reported yet.
- Project execution and log-file verification are pending.

