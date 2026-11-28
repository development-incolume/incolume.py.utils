"""Package utils.tools core."""

import logging
import re
from collections.abc import Collection
from pathlib import Path
from typing import Any

from deprecated import deprecated


def key_versions_2_sort(
    x: Collection[str],
    qdig: int = 0,
    regex: str = '',
) -> str:
    """Sort by SemVer notation.

    :param regex: regex to version format.
    :param qdig: Quantity digits to sort.
    :param x: x[key, value] -> 'git tag -ln' output
    :return: list sorted
    """
    qdig = qdig or 5
    if not isinstance(x, (tuple, list)):
        msg = "'x' must be tuple or list."
        raise TypeError(msg)
    classifies = {
        'post': 9 * 10**qdig,
        'rc': 8 * 10 ** (qdig - 1),
        'alpha': 2 * 10 ** (qdig - 1),
        'a': 2 * 10 ** (qdig - 1),
        'dev': 0,
    }
    regex = regex or r'(\d+)\.(\d+)\.(\d+)((-?\D+)(\d+))?'
    get_major_minor_patch_build = re.compile(regex)
    logging.debug(get_major_minor_patch_build)

    def _extract() -> str:
        values = get_major_minor_patch_build.search(x[0])
        if values is None:
            raise AttributeError
        major = values.group(1)  # type: ignore[union-attr]
        minor = values.group(2)  # type: ignore[union-attr]
        patch = values.group(3)  # type: ignore[union-attr]
        build = values.group(6)  # type: ignore[union-attr]
        build = build or '9' * qdig
        logging.debug('values.group(5): %s', values.group(5))  # type: ignore[union-attr]
        plus = classifies.get(
            re.sub(r'[-.]', '', str(values.group(5)).lower()),  # type: ignore[union-attr]
            0,
        )
        logging.debug('plus: %s', plus)
        build = int(build) + plus
        return f'{major:0>4}{minor:0>2}{patch:0>2}.{build:0>6}'

    try:
        return _extract()
    except AttributeError:
        return str(x[0])


@deprecated(
    reason='Use incolumepy.utils.changelog.update_changelog',
    version='2.6.0-alpha.4',
)
def update_changelog(
    changelog_file: str | Path,
    *,
    reverse: bool = True,
    urlcompare: str = '',
) -> None:
    """Update Changelog.md file.

    :param urlcompare: url compare from repository of project.
    :param reverse: bool.
    :param changelog_file:  changelog full filename.
    :return:
    """
    msg = (
        'This function was replaced. '
        'Use incolumepy.utils.changelog.update_changelog'
    )
    raise NotImplementedError(
        msg,
    )


def logger(
    str_format: str = '',
    datefmt: str = '',
    level: int = 0,
    filelog: Path | None = None,
) -> logging.Logger:
    """Logger function for log.

    :str_format:
    :datefmt:
    :level: can be (logging.DEBUG, logging.INFO, logging.WARNING,
       logging.ERROR, logging.CRITICAL)
    :filelog:
    """
    str_format = str_format or (
        '%(asctime)s;%(levelname)-8s;%(name)s;'
        '%(module)s;%(funcName)s;%(message)s'
    )
    datefmt = datefmt or '%Y/%m/%d %H:%M:%S %z'
    # create logger
    level = level or logging.DEBUG
    filelog = filelog or Path(__file__).with_suffix('.py')

    logging.basicConfig(
        filename=filelog,
        level=level,
        format=str_format,
        datefmt=datefmt,
    )

    console = logging.StreamHandler()
    formatter = logging.Formatter(str_format)
    console.setFormatter(formatter)
    logging.getLogger('').addHandler(console)

    return logging.getLogger()


@deprecated(
    reason='Use pathlib.Path.read_text or pathlib.Path.read_bytes.',
    version='2.6.0a0',
)
def read(*rnames: str | Path) -> str:
    """Return content from file informed in '*rnames'.

    :param rnames:
    :return:
    >> read(os.path.dirname(__file__), 'version.txt')
    '0.9.4'

    >> read(os.path.dirname(__file__), 'README')
    'incolumepy.utils'

    """
    return (
        Path(__file__)
        .parent.joinpath(*rnames)
        .read_text(encoding='utf-8')
        .strip()
    )


def namespace(package_name: str) -> list[str]:
    """Return the namespace.

    Example:
    package_name='incolumepy.package.module'
    ['incolumepy','incolumepy.package'].

    :param package_name: str
    :return: list

    >>> namespace('incolumepy.package.subpackage.module')
    ['incolumepy', 'incolumepy.package', 'incolumepy.package.subpackage']

    >>> namespace('incolumepy.package.module')
    ['incolumepy', 'incolumepy.package']

    >>> namespace('incolumepy.package')
    ['incolumepy']

    >>> namespace('incolumepy')
    ['incolumepy']

    """
    logging.debug('package_name=%s', package_name)
    result: list[Any] = []
    temp = ''
    try:
        bits = package_name.split('.')
    except AttributeError:
        return result

    if len(bits) <= 1:
        logging.debug('bits=%s', bits)
        return bits

    for bit in bits[:-1]:
        temp = f'{temp}.{bit}' if temp else bit
        logging.debug('temp=%s', temp)
        result.append(temp)
    logging.debug('result=%s', result)
    return result
