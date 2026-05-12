import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from call_function import call_function
import json
import sys

# Load environment variables
load_dotenv()

# Read API key
api_key = os.environ.get("OPENROUTER_API_KEY")

# Validate API key
if api_key is None:
    raise RuntimeError(
        "OPENROUTER_API_KEY not found. Make sure you created a .env file."
    )

# Create OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()


available_tools = [
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file,
]

if args.verbose:
    print(f"User prompt: {args.user_prompt}")

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
]



MAX_ITERATIONS = 20

for iteration in range(MAX_ITERATIONS):
    response = client.chat.completions.create(
        model="z-ai/glm-4.5-air:free",
        messages=messages,
        tools=available_tools,
        tool_choice="auto",
        timeout=120,
    )

    if not response.choices:
        raise RuntimeError("No choices returned from model")

    message = response.choices[0].message

    # append assistant response to conversation history
    messages.append(
        {
            "role": "assistant",
            "content": message.content,
            "tool_calls": message.tool_calls,
        }
    )

    # FINAL RESPONSE CASE
    if not message.tool_calls:
        print("Response:")
        print(message.content)
        break

    # TOOL CALL CASE
    function_responses = []

    for tool_call in message.tool_calls:
        function_call_result = call_function(
            tool_call.function,
            verbose=args.verbose,
        )

        if function_call_result is None:
            raise RuntimeError("Function returned None")

        if args.verbose:
            print(f"Iteration: {iteration}")
            print(f"-> {function_call_result}")

        tool_message = {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(function_call_result),
        }

        function_responses.append(tool_message)

    # OpenAI equivalent of:
    # messages.append(types.Content(role="user", parts=function_responses))

    messages.extend(function_responses)

else:
    print("Error: Maximum iterations reached without a final response.")
    raise SystemExit(1)

####

# response = client.models.generate_content
# .text
# role="user"
# parts=[
