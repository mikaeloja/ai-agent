import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_file_path = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        file_path_is_file = os.path.isfile(file_path_abs)
        if not file_path_is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", file_path_abs]
        if args != None:
            command.extend(args)
        command_output = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        return_code = command_output.returncode
        stdout = command_output.stdout
        stderr = command_output.stderr

        output_list = []
        if return_code != 0:
            output_list.append(f"Process exited with code {return_code}")
        
        if stdout == "" and stderr == "":
            output_list.append("No output produced")

        if stdout:
            output_list.append(f"STDOUT:\n{stdout}")

        if stderr:
            output_list.append(f"STDERR:\n{stderr}")

        return "\n".join(output_list)

    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file existing in a specified file path relative to the working directory along with any needed arguments, providing the output as a string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the file to be run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Arguments for the command to be run, defaults to None",
            ),
        },
        required=["file_path"],
    ),
)
