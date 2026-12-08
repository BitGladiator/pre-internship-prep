# Python Data Model & Memory

## 1. Topics Covered

### Mutable vs. Immutable Objects
- Mutable objects can be changed after creation (list, dictionary, set).
- Immutable objects cannot be changed after creation (integer, string, float, boolean, tuple).

### Reference Aliasing
- Assigning one list to another variable does not create a new list.
- Both variables refer to the same object.
- Verified using `id()`.

### Reference Counting
- CPython tracks references to objects.
- Objects with no remaining references become eligible for garbage collection.
- Python also handles reference cycles through its garbage collector.

### Shallow Copy vs. Deep Copy
- `copy.copy()` creates a new outer object but shares nested objects.
- `copy.deepcopy()` creates independent copies of nested objects.
- Tested both using nested lists.

### Mutable Default Argument Trap
- Default arguments are evaluated once when a function is defined.
- Using `items=[]` can cause data to persist across function calls.
- Fixed using `items=None` and creating a new list inside the function.

### Comprehensions
- List comprehension creates lists concisely.
- Dictionary comprehension creates key-value pairs.
- Set comprehension creates unique values.
- Practiced generating squares and filtering even numbers.

## 2. Implementation Summary

Created `mutability_traps.py` with six demonstrations:

1. Reference aliasing using two variables.
2. Shallow copy using `copy.copy()`.
3. Deep copy using `copy.deepcopy()`.
4. Mutable default argument bug.
5. Correct default argument using `None`.
6. List comprehensions for squares and even numbers.

## 3. Complexity Notes

| Operation | Time Complexity |
|---|---|
| List alias assignment | O(1) |
| Shallow copy | O(n) |
| Deep copy | Depends on nested objects |
| List comprehension | O(n) |
| Dictionary comprehension | O(n) |

Here, `n` represents the number of elements processed.

## 4. Terminal Output
<img src="images/Code-Output-01.jpg"></img>
**Result:** All six demonstrations executed successfully.

## 5. Bugs Hit & Fixed

- Demonstrated the mutable default argument bug where values persisted between function calls.
- Fixed it by using `None` and initializing a fresh list inside the function.
- No execution errors encountered.

## 6. Key Learnings

- Assignment and copying are different operations.
- Mutable objects can cause unexpected changes when references are shared.
- Deep copy is useful when nested objects must be independent.
- Avoid mutable default arguments in functions.
- Comprehensions make collection creation concise and readable.
