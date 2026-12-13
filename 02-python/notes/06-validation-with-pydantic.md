# Data Validation with Pydantic

## 1. Topics Covered

- **Pydantic:** Python library for validating data.
- **BaseModel:** Defines the structure and data types of a model.
- **ValidationError:** Raised when input data fails validation.
- **Required and Optional Fields:** Fields can be required or have default values.
- **Field():** Adds constraints such as `min_length`, `ge`, and `gt`.
- **field_validator:** Implements custom validation logic.
- **model_dump():** Converts a model into a Python dictionary.
- **model_dump_json():** Converts a model into JSON.

## 2. Implementation

Created `employee_validator.py`.

Implemented an Employee model with:
- Employee ID, name, age, department, salary, and email.
- Minimum name length validation.
- Age must be at least 18.
- Salary must be greater than zero.
- Custom name and email validation.
- Error handling using `ValidationError`.
- Dictionary conversion using `model_dump()`.

## 3. Validation Rules

| Field | Validation |
|---|---|
| Name | Minimum 2 characters |
| Age | Greater than or equal to 18 |
| Salary | Greater than 0 |
| Email | Must contain `@` |
| Employee ID | Integer |

## 4. Terminal Output
<img src="images/Code-Output-06.jpg" width="600"></img>


## 5. Complexity Analysis

| Operation | Time Complexity |
|---|---|
| Validate one employee | O(k) |
| Validate n employees | O(n × k) |
| Convert model to dictionary | O(k) |

Here, `k` represents the number of fields in an employee record.

## 6. Key Learnings

- Pydantic validates incoming data using model definitions.
- Type hints describe expected types; Pydantic checks incoming values against them.
- `Field()` defines built-in validation constraints.
- `field_validator` allows custom validation.
- `ValidationError` provides details about invalid fields.
- `model_dump()` and `model_dump_json()` help serialize validated data.

