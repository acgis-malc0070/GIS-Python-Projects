# list07.py
import os
import sys

def main() -> None:
    if len(sys.argv) < 2:
        print("Usage:  list07.py <root_folder>")
        sys.exit(1)

    root_folder = sys.argv[1]

    if not os.path.exists(root_folder):
        print(f"{root_folder} does not exist.")
        sys.exit(1)

    # Delayed import
    import arcpy

    found_any = False

    for dirpath, dirnames, filenames in os.walk(root_folder):

        arcpy.env.workspace = dirpath

        # Get all workspaces in this folder
        workspaces = arcpy.ListWorkspaces() or []

        for ws in workspaces:

            # Set workspace to the found workspace
            arcpy.env.workspace = ws

            fcs = arcpy.ListFeatureClasses() or []

            for fc in fcs:
                found_any = True
                full_path = os.path.abspath(os.path.join(ws, fc))
                print(full_path)

    if not found_any:
        print("(No feature classes found)")

if __name__ == "__main__":
    main()
