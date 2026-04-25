# src/processor.py
# Created by CommitGenerator_Edu

# Step 3: Added simple cache
_cache = {}
def cached_get(key):
    if key not in _cache:
        _cache[key] = None
    return _cache[key]

