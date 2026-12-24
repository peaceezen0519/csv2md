> **This is a copy of [csv2md](https://github.com/lzakharov/csv2md) by Lev Zakharov.** Go there for the original releases and questions. Problems with this copy go in [its own tracker](https://github.com/peaceezen0519/csv2md/issues).

# csv2md

Command line tool for converting CSV files into Markdown tables.

## Installation

Install this copy with `pip` from GitHub:

```commandline
pip install git+https://github.com/peaceezen0519/csv2md.git
```

Or from source:

```commandline
git clone https://github.com/peaceezen0519/csv2md.git
cd csv2md
pip install .
```

`pip install csv2md` installs the original project from PyPI, without the changes made in this copy.

### Requirements

- Python 3.10 or later. See https://www.python.org/getit/

## Usage

Generate Markdown table from CSV file:

```commandline
csv2md table.csv
```

Generate Markdown table from TSV file:

```commandline
csv2md -d $'\t' table.tsv
```

Generate Markdown tables from list of CSV files, with a blank line between the tables:

```commandline
csv2md table1.csv table2.csv table3.csv
```

Generate Markdown table from standard input:

```commandline
csv2md < table.csv
```

Save the result to a file:

```commandline
csv2md table.csv > table.md
```

Choose columns and align them. Columns are numbered from zero, and columns that do not exist are ignored:

```commandline
csv2md table.csv -C 0-2,4 -c 1 -r 3
```

`-c` and `-r` count the columns that are left after `-C`. Both accept several numbers, so put the file name before them.

Blank lines before the header are skipped. If something goes wrong, csv2md prints a short message and exits with a code other than 0.

You can also use it right inside your code, for example:

```python
from csv2md.table import Table

with open("input.csv") as f:
    table = Table.parse_csv(f)

print(table.markdown())
```

### Examples

Input file: `simple.csv`

```
year,make,model,description,price
1997,Ford,E350,"ac, abs, moon",3000.00
1999,Chevy,"Venture «Extended Edition»","",4900.00
1996,Jeep,Grand Cherokee,"MUST SELL! air, moon roof, loaded",4799.00
```

Output: `csv2md simple.csv`

```
| year | make  | model                      | description                       | price   |
| ---- | ----- | -------------------------- | --------------------------------- | ------- |
| 1997 | Ford  | E350                       | ac, abs, moon                     | 3000.00 |
| 1999 | Chevy | Venture «Extended Edition» |                                   | 4900.00 |
| 1996 | Jeep  | Grand Cherokee             | MUST SELL! air, moon roof, loaded | 4799.00 |
```

Markdown table:

| year | make  | model                      | description                       | price   |
| ---- | ----- | -------------------------- | --------------------------------- | ------- |
| 1997 | Ford  | E350                       | ac, abs, moon                     | 3000.00 |
| 1999 | Chevy | Venture «Extended Edition» |                                   | 4900.00 |
| 1996 | Jeep  | Grand Cherokee             | MUST SELL! air, moon roof, loaded | 4799.00 |

The same file with three columns, the price aligned right and no padding: `csv2md simple.csv --compact -C 0,1,4 -r 2`

```
| year | make | price |
| --- | --- | -: |
| 1997 | Ford | 3000.00 |
| 1999 | Chevy | 4900.00 |
| 1996 | Jeep | 4799.00 |
```

You can also specify delimiter, quotation characters and alignment (see [Help](#help)).

## Help

To view help run `csv2md -h`:

```commandline
usage: csv2md [-h] [-d DELIMITER] [-q QUOTECHAR] [-C COLUMNS]
              [-c [CENTER_ALIGNED_COLUMNS ...]]
              [-r [RIGHT_ALIGNED_COLUMNS ...]] [-H]
              [--newline-replacement NEWLINE_REPLACEMENT] [--compact]
              [CSV_FILE ...]

Parse CSV files into Markdown tables.

positional arguments:
  CSV_FILE              One or more CSV files to parse

options:
  -h, --help            show this help message and exit
  -d DELIMITER, --delimiter DELIMITER
                        delimiter character. Default is ','
  -q QUOTECHAR, --quotechar QUOTECHAR
                        quotation character. Default is '"'
  -C COLUMNS, --columns COLUMNS
                        comma-separated list of column indices or ranges (from
                        zero) to be processed, e.g. "0,3-5,7". Indices out of
                        range will be ignored
  -c [CENTER_ALIGNED_COLUMNS ...], --center-aligned-columns [CENTER_ALIGNED_COLUMNS ...]
                        column numbers with center alignment (from zero)
  -r [RIGHT_ALIGNED_COLUMNS ...], --right-aligned-columns [RIGHT_ALIGNED_COLUMNS ...]
                        column numbers with right alignment (from zero)
  -H, --no-header-row   specify that the input CSV has no header row.
                        Will create default headers in Excel format
                        (a,b,c,...)
  --newline-replacement NEWLINE_REPLACEMENT
                        replace newlines ('\n' and '\r\n') in cells with this
                        string. Use '&#10;' for renderers that sanitize HTML
  --compact             emit unpadded rows with minimal '---' separators for a
                        leaner source file. Alignment markers still apply
```

## Running Tests

To run the tests, enter:

```commandline
pytest . -v
```

## Issue tracker
Please report problems with this copy here:

https://github.com/peaceezen0519/csv2md/issues

For the original project, use its own tracker:

https://github.com/lzakharov/csv2md/issues
