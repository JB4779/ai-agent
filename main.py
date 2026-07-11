import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function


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

    for call_loop in range(20):

        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0
        )
        
        if response.usage is None:
            raise RuntimeError("AI API request failed")

        if args.verbose:
            print(f'User prompt: {args.user_prompt}\n')   
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        message = response.choices[0].message
        messages.append(message)

        if message.tool_calls:
            
            for tool_call in message.tool_calls:

                result_message = call_function(tool_call, args.verbose)
                if not result_message["content"]:
                    raise RuntimeError("Function returned empty content")
                
                messages.append(result_message)

                if args.verbose:
                    print(f"-> {result_message["content"]}")

        else:
            print(f"\nResponse:\n{response.choices[0].message.content}")
            exit(0)
            
    #end loop
    if not messages:
        print(f'No response received after {call_loop + 1} iterations.')
        exit(1)

    




if __name__ == "__main__":
    main()
