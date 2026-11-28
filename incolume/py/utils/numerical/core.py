"""Nonexequi test."""

# coding: utf-8
from functools import lru_cache


@lru_cache
def milhar(s: str, sep: str = '') -> str:
    """Milhar separator.

    :param s: srt number
    :param sep: separator, default point
    :return: str with 's' separate with 'sep'
    """
    sep = sep or '.'
    group_size = 3
    return (
        s
        if len(s) <= group_size
        else f'{milhar(s[:-group_size], sep)}{sep}{s[-group_size:]}'
    )
