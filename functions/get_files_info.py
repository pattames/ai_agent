import os


def get_files_info(working_directory: str, directory: str) -> str:
    try:
        # Validation
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        # Return info
        result = ""
        for item in os.listdir(target_dir):
            path = os.path.normpath(os.path.join(target_dir, item))
            result += f"- {item}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}\n"
        return result

    except Exception as e:
        return f"Error: {e}"
