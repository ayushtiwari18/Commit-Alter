# src/main.py
# Created by CommitGenerator_Edu

# Step 1: Added config loader
def load_config(path='config.json'):
    import json
    with open(path) as f:
        return json.load(f)


# Step 3: Added environment variable reader
import os
def get_env(key: str, default=None):
    return os.environ.get(key, default)


# Step 5: Added input validation
def validate_input(data):
    if not data:
        raise ValueError('Input cannot be empty')
    return True


# Step 8: Added config loader
def load_config(path='config.json'):
    import json
    with open(path) as f:
        return json.load(f)

