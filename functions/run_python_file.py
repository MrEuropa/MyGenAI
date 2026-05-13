import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

    try:

        absolute_path_wd = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(absolute_path_wd, file_path))


        if os.path.commonpath([absolute_path_wd, target_file_path]) != absolute_path_wd:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'


        command = ["python", target_file_path]
        if args:
            command.extend(args)

        completed_command = subprocess.run(command, capture_output=True, cwd=absolute_path_wd, timeout=30, text=True)

        output_str = []
        if completed_command.returncode != 0:
            output_str.append(f"Process exited with code {completed_command.returncode}")

        if not completed_command.stdout and not completed_command.stderr:
            output_str.append(f"No output produced")
        else:
            output_str.append(f"STDOUT:\n{completed_command.stdout}\nSTDERR:\n{completed_command.stderr}")

        return "\n".join(output_str)

    except Exception as e:
        return f"Error: executing Python file: {e}"





schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to a file to be executed, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="A list of string arguments"
            ),
        },
    ),
)
