"""
Test the high-level compile function

"""

import unittest
from io import StringIO

from lesscpy import compile


class TestCompileFunction(unittest.TestCase):
    """
    Unit tests for the compile function.
    """

    def test_compile_from_stream(self):
        """
        It can compile input from a file-like object
        """

        output = compile(StringIO("a { border-width: 2px * 3; }"), minify=True)
        self.assertEqual(output, "a{border-width:6px;}")

    def test_minified_calc_preserves_mixed_units(self):
        source = StringIO(
            "a { min-height: calc(100vh - 300px); width: calc((100% - 30px) / 2); }"
        )
        self.assertEqual(
            compile(source, minify=True),
            "a{min-height:calc(100vh - 300px);width:calc((100% - 30px) / 2);}",
        )

    def test_universal_selector_whitespace(self):
        for selector, expected in [
            ("div.test > *:last-child", "div.test>*:last-child"),
            ("div.test > * :last-child", "div.test>* :last-child"),
            ("div *[title]", "div *[title]"),
            ("*.child", "*.child"),
            ("*/**/.child", "*.child"),
            ("*/**/ .child", "* .child"),
            ("*\n.child", "* .child"),
        ]:
            with self.subTest(selector=selector):
                source = StringIO(selector + " { border-width: 2px * 3; }")
                self.assertEqual(
                    compile(source, minify=True), expected + "{border-width:6px;}"
                )

    def test_compile_from_file(self):
        """
        It can compile input from a file object
        """
        import tempfile

        with tempfile.NamedTemporaryFile(mode="w+") as in_file:
            in_file.write("a { border-width: 2px * 3; }")
            in_file.seek(0)
            output = compile(in_file, minify=True)
        self.assertEqual(output, "a{border-width:6px;}")

    def test_raises_exception(self):
        """
        Test if a syntax error raises an exception
        """
        from lesscpy.exceptions import CompilationError

        def fail_func():
            compile(StringIO("a }"), minify=True)

        self.assertRaises(CompilationError, fail_func)
