# src/config.py
# Created by CommitGenerator_Edu

# Step 1: Added environment variable reader
import os
def get_env(key: str, default=None):
    return os.environ.get(key, default)

