"""
Configuration file for Campus Event Q&A Assistant.
Handles loading the system prompt from prompt.txt file.
"""

import os


def load_system_prompt() -> str:
    """Load the system prompt from prompt.txt file."""
    # TODO: Get the path to prompt.txt file
    prompt_file_path = "prompt.txt"
    try:
        with open(prompt_file_path,"r") as f:
            return f.read()

       
    # TODO: Handle FileNotFoundError with appropriate message
    except FileNotFoundError:
        raise FileNotFoundError(f"Prompt file not found at {prompt_file_path}")
    
    # TODO: Handle other exceptions with appropriate message
    except Exception as e:
        raise Exception(f"Error loading prompt file: {e}")


def get_system_prompt() -> str:
    """Get the system prompt with user query placeholder."""
    # TODO: Call load_system_prompt() and return the result
    return load_system_prompt()


# TODO: Export the system prompt as SYSTEM_PROMPT
SYSTEM_PROMPT = get_system_prompt()