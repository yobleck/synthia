"""Utility functions etc."""
import os
import time
import traceback

home_dir = os.path.expanduser("~") + "/"


def log(i) -> None:
    """Logging function"""
    with open(f"{home_dir}synthia/test.log", "a") as f:
        f.write(f"{time.asctime()}: {str(i)}\n")


def tryit(func):
    """try except decorator @"""
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            log(f"tryit '{func.__name__}' error: {e}")
            log(traceback.format_exc())
    return inner
