
# KML CLI Editor

A lightweight, interactive command-line tool for editing, cleaning, and splitting large KML (Keyhole Markup Language) files.

When working with massive KML exports from GIS software or Google Earth, standard text editors often freeze, and regular expressions can break the XML structure. This tool uses Python's built-in XML parsing to safely modify KML DOM elements on the fly.

## Features

* **Interactive REPL:** Run the script once and execute multiple commands in a continuous terminal session.
* **Clean Metadata:** Safely strip out bulky `<ExtendedData>` and `<SchemaData>` tags to reduce file size.
* **Geometry Filtering:** Extract specific placemarks by keeping only `Point`, `LineString`, or `Polygon` geometries.
* **Smart Splitting:** Break massive KML files into smaller, manageable chunks while preserving the original document headers and footers.
* **Undo Support:** Made a mistake? Use the `undo` command to revert the KML tree to its previous state.

## Prerequisites

This script relies entirely on Python's Standard Library. No external dependencies or `pip install` commands are required!

* Python 3.6+

## Usage

1. Clone this repository or download the `KMLsplitter.py` script.
2. Open your terminal and run the script:

   ```bash
   python KMLsplitter.py
   ```
3. You will be dropped into the interactive prompt. Use the commands below to manipulate your files.

### Available Commands

| Command | Arguments | Description |
| :--- | :--- | :--- |
| `load` | `<filename.kml>` | Parses and loads the KML file into memory. (Must do this first!) |
| `clean` | *none* | Removes all ExtendedData and SchemaData from Placemarks. |
| `filter` | `Point`, `LineString`, `Polygon` | Removes all Placemarks that do not match the specified geometry. |
| `split` | `<number>` | Splits the currently loaded KML into multiple files containing `<number>` placemarks each. |
| `save` | `<filename.kml>` | Writes the current state of the KML to a new file. |
| `undo` | *none* | Reverts the last `clean` or `filter` action. |
| `help` | *none* | Displays the help menu. |
| `exit` | *none* | Quits the application. |

### Example Session

```
=== Welcome to KML Editor ===
Type 'help' to see commands.

KMLEditor> load my_huge_map.kml
[+] Successfully loaded: my_huge_map.kml

KMLEditor> clean
[+] Cleaned metadata from 5000 placemarks.

KMLEditor> filter Point
[+] Filtered KML down to 3200 Point(s).

KMLEditor> split 1000
[+] Splitting 3200 placemarks into 4 files...
[+] Saved file to: split_output_1.kml
[+] Saved file to: split_output_2.kml
[+] Saved file to: split_output_3.kml
[+] Saved file to: split_output_4.kml

KMLEditor> exit
Exiting
```

