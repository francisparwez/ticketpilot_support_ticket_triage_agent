
import os
import json

from dotenv import load_dotenv
from groq import Groq

from src.tool_schemas import order_tool
from src.order_tools import get_order_status


# 1. Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found!")


# 2. Connect to Groq
client = Groq(api_key=api_key)


# 3. Send customer request with available tool
messages = [
    {
        "role": "system",
        "content": "You are TicketPilot, a helpful customer support assistant."
    },
    {
        "role": "user",
        "content": "Where is my order ORD-1001?"
    }
]

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=[order_tool],
    tool_choice="auto"
)


# 4. Check the LLM response
message = response.choices[0].message

print("LLM Response:")
print(message)


# 5. Execute requested tool calls
if message.tool_calls:

    print("\nExecuting Tool Calls...")

    # Add the assistant's tool-call message to conversation history
    messages.append(message)

    for tool_call in message.tool_calls:

        function_name = tool_call.function.name
        function_args = json.loads(tool_call.function.arguments)

        print(f"\nFunction: {function_name}")
        print(f"Arguments: {function_args}")

        # Execute the requested Python function
        if function_name == "get_order_status":

            result = get_order_status(
                order_id=function_args["order_id"]
            )

        else:
            result = {"error": "Unknown function requested."}

        print(f"Tool Result: {result}")

        # Send the function result back to the LLM
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result)
        })


    # 6. Get the final customer-friendly response
    final_response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    print("\nFinal Customer Support Response:")
    print(final_response.choices[0].message.content)

else:
    print("\nLLM Response:")
    print(message.content)
