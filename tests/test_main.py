import io
import tempfile
from pathlib import Path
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

    def test_blank_line_between_files(self):
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory, "first.csv")
            second = Path(directory, "second.csv")
            first.write_text("a,b\n1,2\n")
            second.write_text("c,d\n3,4\n")

            with (
                mock.patch("sys.argv", ["csv2md", str(first), str(second)]),
                mock.patch("sys.stdout", new_callable=io.StringIO) as mock_stdout,
            ):
                main()

        expected = (
            "| a | b |\n| - | - |\n| 1 | 2 |\n\n| c | d |\n| - | - |\n| 3 | 4 |\n"
        )
        self.assertEqual(expected, mock_stdout.getvalue())

    def test_no_extra_blank_line_for_one_file(self):
        with tempfile.TemporaryDirectory() as directory:
            only = Path(directory, "only.csv")
            only.write_text("a,b\n1,2\n")

            with (
                mock.patch("sys.argv", ["csv2md", str(only)]),
                mock.patch("sys.stdout", new_callable=io.StringIO) as mock_stdout,
            ):
                main()

        self.assertEqual("| a | b |\n| - | - |\n| 1 | 2 |\n", mock_stdout.getvalue())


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
