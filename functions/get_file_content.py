import os
from config import MAX_CHARACTERS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Returns the contents of a specified file relative to the working directory.",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file relative to the working directory.",
                },
            },
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
        is_file = os.path.isfile(target_file)
  

        if is_file:
            if valid_target_file:
                with open(target_file) as file:
                    content = file.read(MAX_CHARACTERS)
                    
                    if file.read(1):
                        content += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
                                
                    return content
            else:
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        else:
            return f'Error: file not found or is not a regular file: "{file_path}"'


    except Exception as e:
        return(f'Error: {e}')