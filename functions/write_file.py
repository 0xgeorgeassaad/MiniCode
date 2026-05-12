from functions.path_in_dir import path_in_dir
import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": (
            "Writes content to a file within the working directory. "
            "Creates parent directories if needed and overwrites existing files. "
            "Use this to create or modify files safely in a sandboxed environment."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": (
                        "Path to the file to write to, relative to the working directory. "
                        "Must stay inside the working directory."
                    ),
                },
                "content": {
                    "type": "string",
                    "description": "The full text content to write into the file.",
                }
            },
            "required": ["file_path", "content"],
            "additionalProperties": False,
        },
    },
}

def write_file(working_directory, file_path, content):
    try:
        target_dir, valid_target_dir = path_in_dir(working_directory, file_path)
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)
        with open(target_dir, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
