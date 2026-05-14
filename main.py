import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions
from functions.call_function import call_function



def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="GenAi Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    content_generator(client, messages, args)


def content_generator(client, messages, args):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0,
        )
    )
    metadata = response.usage_metadata

    if not metadata:
        raise RuntimeError("No usage_metadata property, likely a failed API request")

    function_result_list = []

    if args.verbose and response.function_calls:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")

        for func_call in response.function_calls:
            function_call_result = call_function(func_call, verbose=args.verbose)
            if not function_call_result.parts:
                raise Exception("Empty .parts list from function_call_result")
            if not function_call_result.parts[0].function_response:
                raise Exception("No function_response object for function_call_result.parts[0]")
            if not function_call_result.parts[0].function_response.response:
                raise Exception("No function result in function_call_result.parts[0].function_response")
            function_result_list.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    elif args.verbose and not response.function_calls:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")
        print("Response:")
        print(response.text)
    else:
        print(f"Response:")
        print(response.text)



if __name__ == "__main__":
    main()
