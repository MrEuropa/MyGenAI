import os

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
