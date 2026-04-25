# src/config.py
# Created by CommitGenerator_Edu

# Step 1: Added environment variable reader
import os
def get_env(key: str, default=None):
    return os.environ.get(key, default)


# Step 9: Added input validation
def validate_input(data):
    if not data:
        raise ValueError('Input cannot be empty')
    return True

