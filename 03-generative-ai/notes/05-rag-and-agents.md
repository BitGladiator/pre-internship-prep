# Function / Tool Calling & Agents

## Objective

Build a framework-free tool-calling loop using Python and Gemini.

## Concepts

- Function calling
- Tool declarations
- Function arguments
- Tool execution
- Function results
- Agent loop
- Tool validation and safety

## Implementation

- Script: `main.py`
- SDK: Google Gen AI Python SDK
- Tool 1: `add_numbers`
- Tool 2: `get_order_status`
- Tool execution: Explicit Python dispatcher
- Loop protection: Maximum 5 iterations
- Data: Local sample order dictionary

## Test Results
<img src="images/Code-Output-04.jpg" width="600"></img>

## Conclusion

Pending execution and testing. The project demonstrates how an LLM can request tools, how Python executes them, and how the result returns to the model for a final response.