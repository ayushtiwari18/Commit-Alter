# src/main.py
# Created by CommitGenerator_Edu

# Step 1: Added config loader
def load_config(path='config.json'):
    import json
    with open(path) as f:
        return json.load(f)

