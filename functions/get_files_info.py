import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files and directories in a specified directory, including each item's size and whether it is a directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path relative to the working directory. Defaults to the working directory itself.",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_abs, directory))
        valid_target_directory = os.path.commonpath([working_directory_abs, target_dir]) == working_directory_abs
        is_directory = os.path.isdir(target_dir)
        output_lines = []

        if is_directory:
            if valid_target_directory:
                
                for file in os.listdir(target_dir):
                        file_abs = os.path.normpath(os.path.join(target_dir, file))
                        print(f'{file}: file_size={os.path.getsize(file_abs)} bytes, is_dir={os.path.isdir(file_abs)}')
                
                        output_lines.append(
                            f"(filename): "
                            f"file_size={os.path.getsize(file_abs)} bytes, "
                            f"is_dir={os.path.isdir(file_abs)}"
                        )
                    
                return "\n".join(output_lines)
            
            else:
                return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        else:
            return f'Error: "{directory}" is not a directory'

    except Exception as e:
        return(f'Error: {e}')