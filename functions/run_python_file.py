import os
from google.genai import types
from functions.check_path import check_path
import subprocess

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a specified python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type = types.Type.STRING,
                description = "File path to the desired file relative to the working directory.",
            ),
            "args": types.Schema(
                type = types.Type.STRING,
                description = "Optional arguments to be used as input for the python file"
            )
        }
    )         
)

def run_python_file(working_directory, file_path, args=None):
    absolute_file_path = check_path(working_directory, file_path)
    if "Error:" in absolute_file_path:
        return absolute_file_path
    elif not os.path.isfile(absolute_file_path):
        return f'Error: "{file_path}" does not exist or is not a file.'
    elif not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    command = ["python", absolute_file_path]
    if args:
        command.extend(args)
        print(command)
    try:
        runner = subprocess.run(command, input = working_directory, capture_output = True, text = True, timeout = 30)
    except:
        return f"Error: could not properly execute file {file_path}"
    output_string = ""
    if runner.returncode != 0:
        output_string += f"Process exited with code {runner.returncode}.\n"
    if not runner.stdout and not runner.stderr:
        output_string += f"No output produced.\n"
    else:
        if runner.stdout:
            output_string += f"STDOUT: {runner.stdout}\n"
        if runner.stderr:
            output_string += f"STDERR: {runner.stderr}\n"
    return output_string