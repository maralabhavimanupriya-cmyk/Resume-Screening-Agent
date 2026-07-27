import os

def read_resume(file_path):
    # Check if it's a file, not a directory
    if not os.path.isfile(file_path):
        return None
    
    with open(file_path, "r") as file:
        return file.read()