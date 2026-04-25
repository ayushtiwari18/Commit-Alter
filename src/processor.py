# src/processor.py
# Created by CommitGenerator_Edu

# Step 3: Added simple cache
_cache = {}
def cached_get(key):
    if key not in _cache:
        _cache[key] = None
    return _cache[key]


# Step 4: Added error handler
class AppError(Exception):
    def __init__(self, message, code=500):
        self.message = message
        self.code = code
        super().__init__(self.message)

