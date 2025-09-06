import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file 
from functions.write_file import schema_write_file 
from call_function import call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    system_prompt = """
            You are a helpful AI coding agent.

            When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

            - List files and directories
            - Read the content of a File
            - Write to a file (create or update)
            - Run a python file with optional arguments 

            All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """
    
    if len(sys.argv) < 2:
        print("I need a prompt!")
        sys.exit(1)
    prompt = sys.argv[1]
    verbose_flag = False
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose_flag = True

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    config = types.GenerateContentConfig(
        tools=[available_functions], 
        system_instruction=system_prompt
    )
    
    max_iters = 20
    for i in range(0, max_iters):
        try:
            response = client.models.generate_content(
                model='gemini-2.0-flash-001', 
                contents=messages,
                config=config,
            )
            
            if response is None or getattr(response, 'usage_metadata', None) is None:
                print("Response is Malformed")
                return

            if verbose_flag:
                print(f"User prompt: {prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            # Check if the response has function calls
            if response.function_calls:
                # Add the assistant's response with function calls to messages
                for candidate in response.candidates:
                    messages.append(candidate.content)
                
                # Execute each function call
                for function_call_part in response.function_calls:
                    result = call_function(function_call_part, verbose_flag)
                    messages.append(result)
            else:
                # Check if there's a text response (final answer)
                if response.text:
                    if not verbose_flag:
                        print("Final response:")
                    print(response.text)
                    return
                else:
                    print("No response text or function calls")
                    return
                    
        except Exception as e:
            print(f"Error during generation: {e}")
            return

    print("Max iterations reached")

if __name__ == "__main__":
    main()