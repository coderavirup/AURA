import os


def list_files(folder):

    folder = os.path.expanduser(folder)

    if not os.path.exists(folder):
        return f"Folder not found: {folder}"

    if not os.path.isdir(folder):
        return f"{folder} is not a folder."

    files = os.listdir(folder)

    if not files:
        return f"The folder is empty: {folder}"

    result = f"Files in {folder}:\n\n"

    for i, file in enumerate(files, start=1):
        result += f"{i}. {file}\n"

    return result