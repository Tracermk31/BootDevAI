import os

def check_path(working_directory, path):
    try: 
        working_directory_abs = os.path.abspath(working_directory)
    except:
        return f"Error: {working_directory} is an invalid argument."
    try:
        target_path = os.path.normpath(os.path.join(working_directory_abs, path))
    except:
        return f"Error: {path} is an invalid argument."
    if os.path.commonpath([target_path, working_directory_abs]) != working_directory_abs:
        return f"Error: {path} is outside the permitted scope of the program."
    return target_path