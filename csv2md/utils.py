import string


def column_letter(index):
    """Returns the column letter in Excel format."""
    letters = string.ascii_lowercase
    count = len(letters)
    return letters[index % count] * ((index // count) + 1)


def existing_columns(columns, count):
    """Returns the given column numbers without those a table of `count` columns lacks."""
    return [column for column in columns or [] if -count <= column < count]
