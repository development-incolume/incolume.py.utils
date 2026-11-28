"""Namespace testings."""

import unittest

from incolume.py.utils.tools import namespace


class UtilsTest(unittest.TestCase):
    """Class for test namespace."""

    def test_namespace1(self) -> None:
        """Assert correct namespace with level 1."""
        assert namespace('incolumepy') == ['incolumepy']

    def test_namespace2(self) -> None:
        """Assert correct namespace with level 2."""
        assert namespace('incolumepy.package') == ['incolumepy']

    def test_namespace3(self) -> None:
        """Assert correct namespace with level 3."""
        assert namespace('incolumepy.package.subpackage') == [
            'incolumepy',
            'incolumepy.package',
        ]

    def test_namespace4(self) -> None:
        """Assert correct namespace with level 4."""
        assert namespace('incolumepy.package.subpackage.module') == [
            'incolumepy',
            'incolumepy.package',
            'incolumepy.package.subpackage',
        ]


if __name__ == '__main__':
    unittest.main()
