import redis
import json

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

def get_cache(key):
    value = r.get(key)
    if value:
        return json.loads(value)
    return None

def set_cache(key, value):
    r.set(key, json.dumps(value), ex=3600)