import os

def create_file(name, content=""):
    with open(name, "w") as f:
        f.write(content)
    return f"File {name} created"

def open_folder(path="."):
    os.startfile(path)
    return f"Opened folder: {path}"