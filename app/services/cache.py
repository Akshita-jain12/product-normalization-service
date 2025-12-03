import time
from threading import Lock
from typing import Optional, Any


class InMemoryCache:
    """
    Simple dictionary-based TTL cache.
    """
    def __init__(self):
        self._data = {}  
        self._lock = Lock()

    def get(self, key: str) -> Optional[Any]:
        with self._lock:
            item = self._data.get(key)
            if not item:
                return None

            expiry, value = item
            if time.time() > expiry:
                del self._data[key]
                return None

            return value

    def set(self, key: str, value: Any, ttl: int):
        expiry = time.time() + ttl
        with self._lock:
            self._data[key] = (expiry, value)


cache = InMemoryCache()
