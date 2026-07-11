from pathlib import Path

def create_directory(directory):
    """
    Create a directory if it does not exist.
    """
    Path(directory).mkdir(parents=True, exist_ok=True)


def file_exists(file_path):
    """
    Check whether a file exists.
    """
    return Path(file_path).exists()
