import os

def load_system_prompt(prompt_filename="prompt4.md"):
    """קורא את קובץ הפרומפט מתוך תיקיית prompts"""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prompt_path = os.path.join(base_dir, 'prompts', prompt_filename)
    
    try:
        with open(prompt_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return "ERROR: Prompt file not found."