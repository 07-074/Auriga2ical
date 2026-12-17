# Auriga 2 iCal Converter

A simple Python tool to convert CSV files exported from Auriga into iCalendar (`.ics`) files.

## How to run

First, install the only dependency:

```bash
pip install icalendar
```

Or, using [Pixi](https://pixi.sh/):

```bash
pixi shell
```

Then run the converter:

```bash
python auriga2ical.py --input_file [input] [--output_file output]
```

Or, if using Pixi run:

```bash
pixi run python auriga2ical.py --input_file [input] [--output_file output]
```

The output file defaults to `auriga.ics` if no output path is specified.

Finally, import the generated `.ics` file into your favorite calendar application!
