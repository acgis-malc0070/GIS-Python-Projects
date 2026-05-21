# list06.py
import os
import sys

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage:  list06.py <root_folder>")
        sys.exit(1)

    root_folder = sys.argv[1]

    if not os.path.exists(root_folder):
        print(f"{root_folder} does not exist.")
        sys.exit(1)

    # Delayed import (only after validation)
    import arcpy

    found_any = False

    # Walk through all folders
    for dirpath, dirnames, filenames in os.walk(root_folder):

        arcpy.env.workspace = dirpath

        workspaces = arcpy.ListWorkspaces() or []

        for ws in workspaces:
            found_any = True
            print(os.path.abspath(ws))

    if not found_any:
        print("(No workspaces found)")

if __name__ == "__main__":
    main()
