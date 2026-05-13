import os
from google.genai import types

def write_file(working_directory, file_path, content):

    try:

        absolute_path_wd = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(absolute_path_wd, file_path))

        if os.path.commonpath([absolute_path_wd, target_file_path]) != absolute_path_wd:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error encountered: {e}"





schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the file to be written to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to file"
            )
        },
    ),
)
