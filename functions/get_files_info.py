import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    try:

        absolute_path_wd = os.path.abspath(working_directory)
        target_dir_path = os.path.normpath(os.path.join(absolute_path_wd, directory))

        if os.path.commonpath([absolute_path_wd, target_dir_path]) != absolute_path_wd:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir_path):
            return f'Error: "{directory}" is not a directory'

        result_txt_lst = []

        for item in os.listdir(target_dir_path):
            item_path = os.path.join(target_dir_path, item)
            result_txt_lst.append(f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}")

        return "\n".join(result_txt_lst)

    except Exception as e:
        return f"Error encountered: {e}"





schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
