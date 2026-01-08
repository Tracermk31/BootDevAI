import os
from google.genai import types
from functions.check_path import check_path
from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the information in a file and returns it.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the desired file relative to the working directory.",
            )
        }
    )         
)

def get_file_content(working_directory, file_path):
    absolute_file_path = check_path(working_directory, file_path)
    if "Error:" in absolute_file_path:
        return absolute_file_path
    elif not os.path.isfile(absolute_file_path):
        return f"Error: target path is not a file: {file_path}"
    try:
        file = open(absolute_file_path, "r")
    except:
        return f"Unable to open file at {file_path}"
    try:
        file_content = file.read(MAX_CHARS)
        if file.read(1):
            file_content += f"\nFile '{file_path}' stopped reading at {MAX_CHARS} characters"
    except:
        return f"Unable to read file at {file_path}"
    return file_content