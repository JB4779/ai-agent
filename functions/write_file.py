import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_file = os.path.commonpath([working_directory_abs, target_file]) == working_directory_abs
        is_dir = os.path.isdir(target_file)
  
    except Exception as e:
        return(f'Error: {e}')
    
    if is_dir:
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    if valid_target_file:
        os.makedirs(working_directory_abs, exist_ok = True)   #create the directories if they don't exist
   
        with open(target_file, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{target_file}" ({len(content)} characters written)'
            
    else:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
