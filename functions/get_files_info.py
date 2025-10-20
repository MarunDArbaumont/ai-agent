import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    if target_dir.startswith(full_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    try:
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f"Error: {e}"
    try:
        output = []
        for file in os.listdir(target_dir):
            filepath = os.path.join(target_dir, file)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            output.append(
                f"- {file}: file_size={file_size} bytes, is_dir={is_dir}"
            )
    except Exception as e:
            return f"Error: {e}"
    return "\n".join(output)
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
