# OOP & Type Annotations

## Topics Covered

### 1. Dataclasses
- Used `@dataclass` to reduce boilerplate code.
- Automatically generates methods such as `__init__`, `__repr__`, and `__eq__`.
- Used `@dataclass(frozen=True)` to prevent normal field reassignment after object creation.

### 2. Properties
- Used `@property` to access a method like an attribute.
- Created a calculated `annual_salary` property.
- Avoided storing values that can be calculated from existing fields.

### 3. Dunder Methods
- `__repr__`: Provides a readable representation of an object.
- `__eq__`: Defines how two objects are compared using `==`.
- Dataclasses generate both methods automatically by default.

### 4. Type Annotations
- Added type hints to class fields, function parameters, and return values.
- Used types such as `int`, `str`, `float`, and `list[Employee]`.
- Learned that Python does not enforce type hints automatically at runtime.
- Used mypy for static type checking.

## Implementation – Employee Payroll Model

Created `employee.py` with:

- An immutable `Employee` dataclass.
- An immutable `PayrollSummary` dataclass.
- An `annual_salary` property.
- An `average_monthly_salary` property.
- A `calculate_payroll()` function that calculates total monthly salary and employee count.
- Type hints for all model fields and function signatures.

## Terminal Output
<img src="images/Code-Output-04.jpg" width="600"></img>


## Time & Space Complexity

| Operation | Complexity |
|---|---|
| Create Employee | O(1) |
| Calculate annual salary | O(1) |
| Compare two employees | O(1) |
| Calculate payroll | O(n) |
| Extra space for payroll calculation | O(1) |

## Key Learnings

- Dataclasses simplify classes that mainly store data.
- Frozen dataclasses prevent normal reassignment of fields.
- Properties allow calculated values to be accessed like attributes.
- Dunder methods customize object behavior.
- Type hints improve code readability and help static analysis tools identify mistakes.
- Mypy checks type consistency without executing the program.

## Bugs Hit & Fixed

- No execution issues recorded yet.
- Type-checking verification is pending.

