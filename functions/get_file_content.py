import os
from config import MAX_CHARS
from functions.path_in_dir import path_in_dir

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": (
            "Reads and returns the content of a file within the allowed working directory. "
            "If the file is too large, the content is truncated to a safe limit."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": (
                        "Path to the file to read, relative to the working directory. "
                        "Must not attempt directory traversal outside the working directory."
                    ),
                }
            },
            "required": ["file_path"],
            "additionalProperties": False,
        },
    },
}

def get_file_content(working_directory, file_path):
    try:
        target_dir, valid_target_dir = path_in_dir(working_directory, file_path)
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_dir, "r") as f:
            content = f.read(MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return content
    except Exception as e:
        return f"Error: {e}"
