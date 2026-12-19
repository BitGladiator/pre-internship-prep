import os
import json

from dotenv import load_dotenv
from google import genai


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

if not MODEL:
    raise ValueError("GEMINI_MODEL is missing from .env")

client = genai.Client(api_key=api_key)



def add_numbers(a, b):
    """Add two numbers and return the result."""

    return {
        "result": a + b
    }


ORDERS = {
    "1001": {
        "status": "Shipped",
        "delivery": "Expected tomorrow"
    },
    "1002": {
        "status": "Delivered",
        "delivery": "Delivered yesterday"
    },
    "1003": {
        "status": "Processing",
        "delivery": "Not dispatched yet"
    }
}


def get_order_status(order_id):
    """Retrieve sample order information."""

    order = ORDERS.get(order_id)

    if order is None:
        return {
            "error": "Order not found"
        }

    return order


TOOLS = [
    {
        "type": "function",
        "name": "add_numbers",
        "description": "Add two numbers together.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {
                    "type": "number",
                    "description": "First number"
                },
                "b": {
                    "type": "number",
                    "description": "Second number"
                }
            },
            "required": ["a", "b"]
        }
    },
    {
        "type": "function",
        "name": "get_order_status",
        "description": "Look up the status of a sample order.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The order ID"
                }
            },
            "required": ["order_id"]
        }
    }
]



def execute_tool(name, arguments):

    if name == "add_numbers":

        a = arguments["a"]
        b = arguments["b"]

        if not isinstance(a, (int, float)):
            raise ValueError("a must be a number")

        if not isinstance(b, (int, float)):
            raise ValueError("b must be a number")

        return add_numbers(a, b)

    elif name == "get_order_status":

        order_id = arguments["order_id"]

        if not isinstance(order_id, str):
            raise ValueError("order_id must be text")

        return get_order_status(order_id)

    else:
        raise ValueError(f"Unknown tool: {name}")



def run_agent(user_message):

    print("\nUser:", user_message)

    interaction = client.interactions.create(
        model=MODEL,
        input=user_message,
        tools=TOOLS,
    )
    max_iterations = 5

    for iteration in range(max_iterations):

        function_calls = [
            step
            for step in interaction.steps
            if step.type == "function_call"
        ]
        if not function_calls:
            print("\nAssistant:")
            print(interaction.output_text)
            return

        print("\nTool-calling round:", iteration + 1)

        function_results = []

        for call in function_calls:

            print("\nRequested tool:", call.name)
            print("Arguments:", call.arguments)

            try:
                result = execute_tool(
                    call.name,
                    call.arguments
                )

            except (ValueError, KeyError) as error:
                result = {
                    "error": str(error)
                }

            print("Tool result:", result)

            function_results.append({
                "type": "function_result",
                "name": call.name,
                "call_id": call.id,
                "result": [
                    {
                        "type": "text",
                        "text": json.dumps(result)
                    }
                ]
            })

        interaction = client.interactions.create(
            model=MODEL,
            previous_interaction_id=interaction.id,
            input=function_results,
            tools=TOOLS,
        )

    print("Stopped: maximum tool-calling rounds reached.")



if __name__ == "__main__":

    run_agent("What is 65 plus 35?")

    run_agent("Check the delivery status of order 1001.")
