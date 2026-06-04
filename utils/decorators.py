import functools


def log_action(func):
    """Decorator that logs every call to a service method."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[log] {func.__name__} called")
        return func(*args, **kwargs)
    return wrapper
