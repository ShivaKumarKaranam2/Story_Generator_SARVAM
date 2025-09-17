
import os
from datetime import datetime

def save_text(text: str, username: str, filename: str = None) -> str:
    """
    Save story text to a file under outputs/{username}/stories/.

    Parameters:
        text (str): Story text
        username (str): User folder
        filename (str): Optional filename (defaults to timestamp.txt)

    Returns:
        str: Path to saved text file
    """
    try:
        # Create user folder
        user_folder = os.path.join("outputs", username, "stories")
        os.makedirs(user_folder, exist_ok=True)

        # Generate filename if not provided
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"story_{timestamp}.txt"

        file_path = os.path.join(user_folder, filename)

        # Write text to file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"[FileUtils] Story text saved at: {file_path}")
        return file_path

    except Exception as e:
        print(f"[FileUtils Error] Failed to save text: {e}")
        return ""


def list_files(username: str, file_type: str = "stories") -> list:
    """
    List files for a given user and file type (stories/audio).

    Parameters:
        username (str): User folder
        file_type (str): 'stories' or 'audio'

    Returns:
        list: List of file paths
    """
    folder_path = os.path.join("outputs", username, file_type)
    if not os.path.exists(folder_path):
        return []
    files = [os.path.join(folder_path, f) for f in os.listdir(folder_path)
             if os.path.isfile(os.path.join(folder_path, f))]
    return sorted(files, reverse=True)  # Latest first


def get_file_content(file_path: str) -> str:
    """
    Read and return content of a text file.

    Parameters:
        file_path (str): Path to the text file

    Returns:
        str: File content
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"[FileUtils Error] Failed to read file: {e}")
        return ""
