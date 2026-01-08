import os
from google.genai import types
from functions.check_path import check_path

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            )
        }
    )         
)

def get_files_info(working_directory, directory = "."):
    absolute_directory_path = check_path(working_directory, directory)
    if "Error:" in absolute_directory_path:
        return absolute_directory_path
    item_list = os.listdir(absolute_directory_path)
    info = ""
    for item in item_list:
        path = f"{absolute_directory_path}/{item}"
        try:
            info += f" - {item}:"
        except:
            return f"Error: Could not get the name for {item}. Somehow."
        try:
            file_size = os.path.getsize(path)
        except:
            return f"Error: could not get the filesize for {item}."
        info += f" filesize = {file_size},"
        try:
            is_dir = os.path.isdir(path)
        except:
            return f"Error: Could not get directory status for {item}"
        info += f" is_dir = {is_dir}"
    return info