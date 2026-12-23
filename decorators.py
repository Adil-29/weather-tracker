import functools
import time


def retry(times=3, delay=2, exceptions=(Exception,)):
    """Try a function up to `times` times, doubling the wait after each failure."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            wait = delay
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as error:
                    if attempt == times:
                        raise
                    print(f"{func.__name__} failed ({error}); retry {attempt}/{times - 1} in {wait}s")
                    time.sleep(wait)
                    wait *= 2
        return wrapper
    return decorator


def timer(func):
    """Print how long a function takes, even if it raises."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__} took {time.perf_counter() - start:.2f}s")
    return wrapper
