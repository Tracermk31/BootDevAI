import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from callable_functions import callable_functions
from callable_functions import call_function
from config import AGENT_LIMIT

def parser():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type = str, help = "User prompt")
    parser.add_argument("--verbose", action = "store_true", help = "Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    return messages, args

def agent_logic(response, args):
    if response.usage_metadata == None:
        raise RuntimeError("Unable to retrive metadata from AI Model.")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    if response.function_calls:
        function_results = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call)
            if not function_call_result.parts:
                raise Exception("Parts list of function call result should not be empty.")
            if not function_call_result.parts[0].function_response:
                raise Exception("Function Response should not be None.")
            if not function_call_result.parts[0].function_response.response:
                raise Exception("Function results should not be None")
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        return function_results
    else:
        print(f"Final Response: {response.text}")
        return None


def run():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API key not found. Verify file integrity.")
    client = genai.Client(api_key = api_key)
    count = 0
    messages, args = parser()
    while True:
        response = client.models.generate_content(
            model = 'gemini-2.5-flash', 
            contents = messages,
            config=types.GenerateContentConfig(
                tools=[callable_functions],
                system_instruction=system_prompt)
        )
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)
        count += 1
        function_results = agent_logic(response, args)
        if function_results:
            messages.append(types.Content(role="user", parts=function_results))
        else:
            break
        if count > AGENT_LIMIT:
            print(f"AI agent limit of {AGENT_LIMIT} reached. Force exitting program.")
            exit(1)

def main():
    run()

if __name__ == "__main__":
    main()
