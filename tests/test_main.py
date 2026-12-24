import io
from unittest import TestCase, mock

from csv2md.__main__ import main


class TestMain(TestCase):
    @mock.patch("sys.argv", ["csv2md", "--compact"])
    @mock.patch("sys.stdin", io.StringIO("year,make\n1997,Ford\n"))
    @mock.patch("sys.stdout", new_callable=io.StringIO)
    def test_compact_flag(self, mock_stdout):
        main()
        expected = "| year | make |\n| --- | --- |\n| 1997 | Ford |"
        self.assertEqual(expected, mock_stdout.getvalue().strip())

    @mock.patch("sys.argv", ["csv2md", "--compact", "-H"])
    @mock.patch("sys.stdin", io.StringIO("1997,Ford\n1999,Chevy\n"))
    @mock.patch("sys.stdout", new_callable=io.StringIO)
    def test_compact_flag_no_header_row(self, mock_stdout):
        main()
        expected = "| a | b |\n| --- | --- |\n| 1997 | Ford |\n| 1999 | Chevy |"
        self.assertEqual(expected, mock_stdout.getvalue().strip())


class TestMainExceptions(TestCase):
    @mock.patch("sys.argv", ["csv2md", "missing.csv"])
    def test_missing_file(self):
        with self.assertRaises(SystemExit) as cm:
            main()

        self.assertEqual(
            cm.exception.code,
            "Error: file 'missing.csv' not found",
        )

    @mock.patch("sys.argv", ["csv2md", "secret.csv"])
    @mock.patch("builtins.open", side_effect=PermissionError)
    def test_permission_denied(self, mock_open):
        with self.assertRaises(SystemExit) as cm:
            main()

        self.assertEqual(
            cm.exception.code,
            "Error: open 'secret.csv': permission denied",
        )

    @mock.patch("sys.argv", ["csv2md", "-d", "ab"])
    @mock.patch("sys.stdin", io.StringIO("a,b\n1,2\n"))
    def test_invalid_delimiter_with_piped_input(self):
        with self.assertRaises(SystemExit) as cm:
            main()

        self.assertIn('"delimiter" must be', cm.exception.code)

    @mock.patch("sys.argv", ["csv2md"])
    @mock.patch(
        "sys.stdin", io.TextIOWrapper(io.BytesIO(b"caf\xe9,b\n"), encoding="utf-8")
    )
    def test_undecodable_piped_input(self):
        with self.assertRaises(SystemExit) as cm:
            main()

        self.assertIn("can't decode byte 0xe9", cm.exception.code)
