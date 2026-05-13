import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):

    try:

        absolute_path_wd = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(absolute_path_wd, file_path))

        if os.path.commonpath([absolute_path_wd, target_file_path]) != absolute_path_wd:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path) as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string

    except Exception as e:
        return f"Error encountered: {e}"





schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the contents of a file in a specified directory relative to the working directory as a string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to a file from which to return the content from, relative to the working directory",
            ),
        },
    ),
)
