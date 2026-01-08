import os
from google.genai import types
from functions.check_path import check_path

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Takes a content argument and writes it into a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the desired file relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description = "Desired content to write into the file."
            )
        }
    )         
)

def write_file(working_directory, file_path, content):
    absolute_file_path = check_path(working_directory, file_path)
    if "Error:" in absolute_file_path:
        return absolute_file_path
    elif os.path.isdir(absolute_file_path):
        return f"Error: target path is not a file: {file_path}"
    parent_file_path = absolute_file_path.removesuffix(file_path)
    os.makedirs(parent_file_path, exist_ok=True)
    try:
        file = open(absolute_file_path, "w")
    except:
        return f"Error: Unable to open file '{file_path}'"
    try:
        file.write(content)
    except:
        return f"Error: Unable to write file '{file_path}'"
    return f"Successfully wrote to '{file_path}' ({len(content)} characters written)"