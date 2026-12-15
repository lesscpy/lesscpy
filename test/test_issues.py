"""
lesscpy reported issues tests.
"""

import unittest
from pathlib import Path

import lesscpy
from test.core import find_and_load_cases


class IssuesTestCase(unittest.TestCase):
    def test_issue78_minified(self):
        fixtures = Path(__file__).parent
        with (fixtures / "less/issues/issue78.less").open() as source:
            result = lesscpy.compile(source, minify=True)
        expected = (fixtures / "css/issues/issue78.min.css").read_text().rstrip()
        self.assertEqual(expected, result)


find_and_load_cases(
    IssuesTestCase, less_dir="less/issues", css_dir="css/issues", css_minimized=False
)
