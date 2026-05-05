import os
import argparse
from dotenv import load_dotenv
from google import genai



def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="GenAi Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    prompt = args.user_prompt
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    metadata = response.usage_metadata

    if not metadata:
        raise RuntimeError("No usage_metadata property, likely a failed API request")

    prompt_tokens = metadata.prompt_token_count
    response_tokens = metadata.candidates_token_count

    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")
    print("Response:")
    print(response.text)



if __name__ == "__main__":
    main()
