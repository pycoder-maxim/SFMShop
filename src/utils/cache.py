# src/utils/cache.py
_cache = {}

def get(key):
    return _cache.get(key)

def set(key, value):
    _cache[key] = value

def clear():
    _cache.clear()

def has(key):
    return key in _cache
