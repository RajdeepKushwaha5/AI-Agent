import os
import subprocess
from google.genai import types 

def run_python_file(working_directory: str, file_path: str, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        if not file_path.endswith(".py"):
            return f'File "{file_path}" not found'
        return f'File "{file_path}" not found'
    if not file_path.endswith(".py"):
        return f'File "{file_path}" not found'
    try:
        final_args = ["python3", abs_file_path] + args
        output = subprocess.run(
            final_args,
            cwd=abs_working_dir,
            timeout=30,
            capture_output=True,
            text=True
        )
        stdout = output.stdout.strip()
        stderr = output.stderr.strip()
        result = f"STDOUT:\n{stdout}\nSTDERR:\n{stderr}"
        if not stdout and not stderr:
            result += "\nNo output produced."
        if output.returncode != 0:
            result += f"\nProcess exited with code {output.returncode}"
        return result
    except Exception as e:
        return f'Error: executing python file : {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with python3 interpreter. Accept additional CLI args as an optional array.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional array of strings to be used as the CLI args for the python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                )
            ),
        },
    ),
)