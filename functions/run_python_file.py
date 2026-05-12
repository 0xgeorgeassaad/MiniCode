from functions.path_in_dir import path_in_dir
import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": (
            "Executes a Python file within the working directory using a controlled subprocess. "
            "Returns stdout, stderr, and execution status. "
            "Use this to run Python scripts safely in a sandboxed environment."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": (
                        "Path to the Python file to execute, relative to the working directory. "
                        "Must end with .py and stay within the working directory."
                    ),
                },
                "args": {
                    "type": "array",
                    "description": (
                        "Optional list of command-line arguments to pass to the Python script."
                    ),
                    "items": {
                        "type": "string"
                    }
                }
            },
            "required": ["file_path"],
            "additionalProperties": False,
        },
    },
}

def run_python_file(working_directory, file_path, args=None):
    try:
        target_dir, valid_target_dir = path_in_dir(working_directory, file_path)
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        absolute_file_path = target_dir
        command = ["uv", "run", "python", absolute_file_path]
        if args:
            command.extend(args)
        result = subprocess.run(
            command, 
            cwd=working_directory, 
            capture_output=True,
            text=True, 
            timeout=30
        )
        output = ""
        if result.returncode != 0:
            output += f"\nProcess exited with code {result.returncode}"
        if len(result.stderr) == 0 and len(result.stdout) == 0:
            output += "\nNo output produced"
        else:
            output += f"\nSTDOUT: {result.stdout}"
            output += f"\nSTDERR: {result.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
