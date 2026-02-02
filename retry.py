import time
from typing import Callable


def retry(operation: Callable, max_attempts: int = 3, delay: float = 0.5):
    last_exception = None

    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except Exception as e:
            last_exception = e
            time.sleep(delay)

    raise last_exception
