import os

def get_files_info(working_directory, directory="."):

    try:

        absolute_path_wd = os.path.abspath(working_directory)
        target_dir_path = os.path.normpath(os.path.join(absolute_path_wd, directory))
        valid_target_dir = os.path.commonpath([absolute_path_wd, target_dir_path]) == absolute_path_wd
        is_directory = os.path.isdir(target_dir_path)
        target_dir_items = os.listdir(target_dir_path)

        if not valid_target_dir:
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

        if not is_directory:
            raise Exception(f'Error: "{directory}" is not a directory')

        result_txt_lst = []

        for item in target_dir_items:
            item_path = target_dir_path + f"/{item}"
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            current_txt = f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
            result_txt_lst.append(current_txt)

        return "\n".join(result_txt_lst)

    except Exception as e:
        return f"Error encountered: {e}"
