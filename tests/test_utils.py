from unittest import TestCase

from csv2md.utils import column_letter, existing_columns


class TestUtils(TestCase):
    def test_column_letter(self):
        self.assertEqual(column_letter(0), "a")
        self.assertEqual(column_letter(4), "e")
        self.assertEqual(column_letter(30), "ee")

    def test_existing_columns(self):
        self.assertEqual(existing_columns([0, 2, 3, 10], 3), [0, 2])
        self.assertEqual(existing_columns([-1, -3, -4], 3), [-1, -3])
        self.assertEqual(existing_columns([0], 0), [])
        self.assertEqual(existing_columns(None, 3), [])
