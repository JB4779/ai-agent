import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt


load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY not found. Did you create a .env file?")



def main():

    client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="What's your question?")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )
    
    if response.usage is None:
        raise RunTimeError("AI API request failed")

    if args.verbose:
        print(f'User prompt:\n{messages[0]["content"]}\n')   
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    print(f"\nResponse:\n{response.choices[0].message.content}")
   

if __name__ == "__main__":
    main()
