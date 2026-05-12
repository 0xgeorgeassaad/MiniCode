import os


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)"
                }
            },
            "required": []
        },
    },
}


def get_size(path="."):
    if os.path.isfile(path):
        return os.path.getsize(path)
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            # Skip if it is a symbolic link
            if not os.path.islink(fp):
                total_size += os.path.getsize(fp)
    return total_size


def get_files_info(working_directory, directory="."):
    try:
        p = lambda d, f: os.path.normpath(os.path.join(d, f))
        fixed_str = f"Result for {'current' if directory == '.' else f"'{directory}'"} directory: \n "

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        # Will be True or False
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )
        if not valid_target_dir:
            return (
                fixed_str
                + f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
            )
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        files = os.listdir(target_dir)
        items = []
        for file in files:
            filepath = p(target_dir, file)
            items.append(
                f"- {file}: file_size={get_size(filepath)} bytes, is_dir={os.path.isdir(filepath)}"
            )
        return fixed_str + "\n ".join(items)
    except Exception as e:
        return f"Error: {e}"
