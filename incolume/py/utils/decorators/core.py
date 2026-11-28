"""Decorators module."""

import logging
import sys
from collections.abc import Callable
from functools import wraps
from time import time


def nonexequi(a_func: Callable) -> Callable:
    """Decorate when apply over def.

    the def dont work, but return a message informing that skip.

    :param a_func: any function
    :return: str = "Skip: a_function_name"
    """

    @wraps(a_func)
    def wrap_the_function(*args: object, **kwargs: object) -> str:
        logging.debug('%s(%s, %s).', a_func.__name__, args, kwargs)
        return f'Skiped: {a_func.__name__}'

    return wrap_the_function


def time_it(func: Callable) -> Callable:
    """Retorne a string with execution time.

    :param func: instance of Function
    :return: string in miliseconds
    """

    @wraps(func)
    def wrapper(*args: object, **kwargs: object) -> object:
        start = time()
        result = func(*args, **kwargs)
        end = time()
        sys.stdout.write(f'{func.__name__}: {1000 * (end - start):3.5f} ms\n')
        return result

    return wrapper
