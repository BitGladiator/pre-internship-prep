# Tabular Data & HTTP Clients

## 1. Topics Covered

- **Pandas:** Python library for working with tabular data.
- **DataFrame:** Table-like structure containing rows and columns.
- **CSV Handling:** Reading CSV files using `pd.read_csv()`.
- **Data Selection:** Selecting columns and filtering rows.
- **Missing Data:** Handling missing values using `isnull()`, `dropna()`, and `fillna()`.
- **Data Grouping:** Using `groupby()` for department-wise analysis.
- **HTTP Requests:** Communicating with external APIs using Requests.
- **HTTP Methods:** GET, POST, PUT, PATCH, DELETE.
- **Status Codes:** Understanding common HTTP response codes.
- **Error Handling:** Using `raise_for_status()` and request exceptions.

## 2. Implementation

Created `employee_analyzer.py`.

Implemented the following features:

- Read employee records from `employees.csv`.
- Display all employee records.
- Calculate average salary.
- Filter employees belonging to the IT department.
- Calculate department-wise average salary.
- Send a GET request to JSONPlaceholder.
- Extract and display user name and email.
- Handle network errors and unsuccessful HTTP responses.

## 3. Important Commands

| Command | Purpose |
|---|---|
| `pd.read_csv()` | Read CSV files |
| `df.head()` | Display first 5 rows |
| `df.shape` | Get rows and columns |
| `df.isnull().sum()` | Count missing values |
| `df.fillna()` | Replace missing values |
| `df.groupby()` | Group records |
| `requests.get()` | Send GET request |
| `requests.post()` | Send POST request |
| `response.json()` | Convert JSON response into Python data |
| `response.raise_for_status()` | Raise an error for unsuccessful HTTP status |

## 4. Terminal Output
<img src="images/Code-Output-07.jpg" width="600"></img>

## 5. Complexity Analysis

| Operation | Time Complexity |
|---|---|
| Read CSV | O(n) |
| Filter employees | O(n) |
| Calculate average salary | O(n) |
| Group by department | O(n) |
| HTTP request | Depends on network and server |

Here, `n` represents the number of employee records.

## 6. Key Learnings

- Pandas simplifies working with structured data.
- DataFrames represent tabular information.
- Boolean filtering helps retrieve specific records.
- Missing values can be identified and handled using Pandas.
- `groupby()` helps perform grouped calculations.
- Requests allows Python applications to communicate with APIs.
- HTTP status codes indicate the result of a request.
- Timeouts and exception handling make API calls more reliable.
- JSON responses can be converted into Python dictionaries.

## 7. Project Structure

```text
day-18-data-http/
├── employees.csv
└── employee_analyzer.py

notes/
└── 06-tabular-data-and-http.md
```

## 8. Completion Checklist

- [ ] Install Pandas.
- [ ] Understand DataFrames and Series.
- [ ] Read and analyze CSV files.
- [ ] Practice filtering and grouping.
- [ ] Handle missing values.
- [ ] Install Requests.
- [ ] Make GET and POST requests.
- [ ] Handle HTTP errors and timeouts.
- [ ] Complete Employee Data Analyzer.
- [ ] Run the project and verify output.

**Status:** Documentation prepared; project execution not yet confirmed.