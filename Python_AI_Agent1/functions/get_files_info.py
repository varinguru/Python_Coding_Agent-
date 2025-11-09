import os 
# README.md: file_size=1032 bytes, is_dir=False
# src: file_size=128 bytes, is_dir=True
# package.json: file_size=1234 bytes, is_dir=False
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_working_directory = os.path.abspath(working_directory)
    abs_directory = ""  
    if directory is None:
        abs_directory = os.path.abspath(working_directory)
    else:
        abs_directory = os.path.abspath(os.path.join(working_directory,directory))
    if not abs_directory.startswith(abs_working_directory):
        return f'Error: Directory "{directory}" is outside the working directory.'
    final_response =""
    contents = os.listdir(abs_directory)
    for content in contents:
        content_path = os.path.join(abs_directory, content)
        is_dir = os.path.isdir(content_path)
        file_size = os.path.getsize(content_path) if not is_dir else 0
        relative_path = os.path.relpath(content_path, abs_working_directory)
        final_response += f"# {relative_path}: file_size={file_size} bytes, is_dir={is_dir}\n"
    return final_response

# Function declaration 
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