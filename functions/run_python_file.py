import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": (
            "Executes a Python file inside the working directory and returns "
            "its standard output, standard error, and exit status. Use this "
            "function whenever the user asks to run or execute a Python file."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": (
                        "Path to the Python file to execute, relative to the "
                        "working directory, such as 'tests.py' or 'main.py'."
                    ),
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": (
                        "Optional command-line arguments to pass to the Python file."
                    ),
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
      
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
        is_file = os.path.isfile(target_file)


        command = ["python", target_file]
        if args is not None:
            command.extend(args)
        output: str = ""


        if not is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
 
        if valid_target_file:
 
            if target_file.endswith(".py"):
                result = subprocess.run(command, capture_output=True, text=True, timeout=30)
 
                if result.returncode != 0:
                    output = F'Process exited with return code {result.returncode} '
 
                if not result.stdout and not result.stderr:
                    output += f'No output produced '
                else:
                    output += f'STDOUT: {result.stdout} STDERR: {result.stderr} '
                return output             
 
            else:
                return f'Error: "{file_path}" is not a Python file'
 
        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    except Exception as e:
        return(f'Error: {e}')