"""incolumepy.utils.files module."""

# !/usr/bin/python
# coding: utf-8
import logging
import os
from pathlib import Path
from typing import Any

from deprecated import deprecated

__author__ = '@britodfbr'


@deprecated(
    version='1.6.0',
    reason=(
        'Replaced for pathlib.Path.glob or pathlib.Path.rglob. '
        'WARNNING: will be removed 2.0.0'
    ),
)
def ll(  # pragma: no cover
    path: str | Path = '.',
    ext: str | None = None,
    *,
    string: bool = True,
    recursive: bool = False,
) -> list[Any]:
    """Recursive or single list of file on directory.

    recursive=True return list recursive,
    string=True return list of string(path+file),
    string=False return list of tuple(path, file)

    :param path: path on Operation System
    :param ext: extention look for  file
    :param string: Bool
    :param recursive: Bool
    :return: absolute path of file

    """
    if (not string and recursive) and not ext:
        return [
            (p, file)
            for p, _, files in os.walk(Path(path).resolve())
            for file in files
        ]
    if (not string and recursive) and ext:
        return [
            (p, file)
            for p, _, files in os.walk(Path(path).resolve())
            for file in files
            if file.lower().endswith(ext)
        ]
    if (string and recursive) and not ext:
        return [
            str(Path(p) / file)
            for p, _, files in os.walk(Path(path).resolve())
            for file in files
        ]
    if not string and not recursive:
        return [
            (path, nome.name)
            for nome in Path(path).iterdir()
            if nome.is_file()
        ]
    return [
        str(Path(path) / nome.name)
        for nome in Path(path).iterdir()
        if nome.is_file()
    ]


def preserve_file(file_orig: str | Path) -> None:
    """Preserve original content of a file.

    :param file_orig: string with path file
    :return: True if sucess.
    """
    msg = 'Lançamento futuro..'
    raise NotImplementedError(msg)


def _raise_if_exists(path: str | Path) -> None:
    """Raise when file already exists."""
    if Path(path).is_file():
        msg = 'Arquivo existente: '
        raise OSError(msg, path)


def realfilename(
    filebase: str | Path,
    ext: str | None = None,
    digits: int = 2,
    *,
    separador: bool = True,
) -> Path:
    """Return real file name for filebase.

    :param filebase:
    :param ext:
    :param digits:
    :param separador:
    :return:
    """
    count = 0
    sufix = {'default': 'txt', 0: 'txt', 1: None, 2: None}

    if len(str(filebase).split('.')) > 1:
        prefix = Path(Path(filebase).parent).resolve()
        basename = Path(filebase).name

        filebase, sufix[1] = basename.split('.')

        filebase = f'{prefix}/{filebase}'

    if ext:
        sufix[2] = ''.join([i for i in ext if i.isalpha()])
        ext = sufix[2]
    elif sufix[1]:
        ext = sufix[1]
    else:
        ext = sufix['default']

    dir_name = Path(filebase).parent
    Path(Path(dir_name).resolve()).mkdir(
        mode=0o777, exist_ok=True, parents=True
    )

    sep = '_' if separador else ''

    while True:
        if count <= 0:
            filename = f'{filebase}.{ext}'
        else:
            filename = (
                f'{{}}{{}}{{:0>{digits}}}.{{}}'  # pylint: disable=C0209
            ).format(filebase, sep, count, ext)
        try:
            _raise_if_exists(filename)
            logging.debug('Nome sugerido: %s', filebase)
            return Path(filename)
        except OSError as e:
            logging.warning(e)
        finally:
            count += 1
