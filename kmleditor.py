import xml.etree.ElementTree as ET
import math
import os
import sys

class KMLEditor:
    def __init__(self, filepath):
        self.filepath = filepath
        self.tree = None
        self.root = None

        self.ns_url = 'http://www.opengis.net/kml/2.2'
        self.ns = {'kml': self.ns_url}
        ET.register_namespace('', self.ns_url)

    def load(self):
        try:
            self.tree = ET.parse(self.filepath)
            self.root = self.tree.getroot()
            print(f"[+] Successfully loaded: {self.filepath}")
            return True
        except FileNotFoundError:
            print(f"[-] Error: Could not find file '{self.filepath}'.")
            return False
        except ET.ParseError:
            print(f"[-] Error: '{self.filepath}' is not a valid XML/KML file.")
            return False

    def get_placemarks(self):
        return self.root.findall('.//kml:Placemark', self.ns)

    def clean_data(self):
        placemarks = self.get_placemarks()
        cleaned_count = 0

        for pm in placemarks:
            ext_data = pm.find('kml:ExtendedData', self.ns)
            schema_data = pm.find('kml:SchemaData', self.ns)

            if ext_data is not None:
                pm.remove(ext_data)
                cleaned_count += 1
            if schema_data is not None:
                pm.remove(schema_data)

        print(f"[+] Cleaned metadata from {cleaned_count} placemarks.")

    def filter_by_geometry(self, geometry_type='Point'):
        placemarks = self.get_placemarks()
        parent = self._get_parent_node()

        if parent is None:
            print("[-] Could not find Document or Folder to filter.")
            return

        kept = 0
        for pm in placemarks:
            if pm.find(f'.//kml:{geometry_type}', self.ns) is None:
                parent.remove(pm)
            else:
                kept += 1

        print(f"[+] Filtered KML down to {kept} {geometry_type}(s).")

    def save(self, output_filepath):
        self.tree.write(output_filepath, encoding='utf-8', xml_declaration=True)
        print(f"[+] Saved file to: {output_filepath}")

    def split(self, chunk_size=2000, output_prefix="split_output"):
        placemarks = self.get_placemarks()
        total = len(placemarks)
        parent = self._get_parent_node()

        if parent is None:
            print("[-] Could not find Document or Folder node.")
            return

        for pm in placemarks:
            parent.remove(pm)

        chunks = math.ceil(total / chunk_size)
        print(f"[+] Splitting {total} placemarks into {chunks} files...")

        for i in range(chunks):
            chunk_pms = placemarks[i*chunk_size : (i+1)*chunk_size]
            for pm in chunk_pms:
                parent.append(pm)

            filename = f"{output_prefix}_{i+1}.kml"
            self.save(filename)

            for pm in chunk_pms:
                parent.remove(pm)

    def _get_parent_node(self):
        parent = self.root.find('.//kml:Document', self.ns)
        if parent is None:
            parent = self.root.find('.//kml:Folder', self.ns)
        return parent

# --- Interactive Terminal Shell ---
def print_help():
    print("\nAvailable Commands:")
    print("  load <filename>    - Load a KML file into memory")
    print("  clean              - Remove ExtendedData and SchemaData")
    print("  filter <type>      - Keep only specific geometry (Point, LineString, Polygon)")
    print("  split <size>       - Split the loaded KML into multiple files")
    print("  save <filename>    - Save the current state to a new file")
    print("  help               - Show this menu")
    print("  exit               - Quit the program\n")

if __name__ == "__main__":
    print("=== Welcome to KML Editor ===")
    print("Type 'help' to see commands.")

    editor = None

    while True:
        try:
            # 1. Get user input and split it into words
            raw_input = input("\nKMLEditor> ").strip().split()

            # If they just pressed Enter, do nothing and loop back
            if not raw_input:
                continue

            # 2. Separate the main command from the arguments
            command = raw_input[0].lower()
            args = raw_input[1:]

            # 3. Handle commands
            if command == 'exit' or command == 'quit':
                print("Exiting")
                sys.exit(0)

            elif command == 'help':
                print_help()

            elif command == 'load':
                if len(args) < 1:
                    print("[-] Please specify a file: load <filename.kml>")
                else:
                    editor = KMLEditor(args[0])
                    if not editor.load():
                        editor = None # Reset if load failed

            else:
                # For all other commands, a file must be loaded first
                if editor is None:
                    print("[-] load a file first")
                    continue

                if command == 'clean':
                    editor.clean_data()

                elif command == 'filter':
                    if len(args) < 1 or args[0] not in ['Point', 'LineString', 'Polygon']:
                        print("[-] Please specify a valid geometry: filter [Point|LineString|Polygon]")
                    else:
                        editor.filter_by_geometry(args[0])

                elif command == 'split':
                    if len(args) < 1 or not args[0].isdigit():
                        print("[-] Please specify a valid number: split <number>")
                    else:
                        editor.split(chunk_size=int(args[0]))

                elif command == 'save':
                    if len(args) < 1:
                        print("[-] Please specify an output filename: save <filename.kml>")
                    else:
                        editor.save(args[0])

                else:
                    print(f"[-] Unknown command: '{command}'. Type 'help' for a list of commands.")

        # Gracefully handle Ctrl+C to exit
        except KeyboardInterrupt:
            print("\nExiting")
            sys.exit(0)