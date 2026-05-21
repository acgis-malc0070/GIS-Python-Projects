# list04.py
import os
import sys

def print_usage() -> None:
    print("Usage:  list04.py <root_folder>")

def main() -> None:
    # 1) Validate args BEFORE importing arcpy (delayed import)
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    root_arg = sys.argv[1]

    # 2) Resolve root folder path (relative to script if not absolute)
    script_folder = os.path.dirname(os.path.abspath(__file__))
    if os.path.isabs(root_arg):
        root_path = os.path.normpath(root_arg)
    else:
        root_path = os.path.normpath(os.path.join(script_folder, root_arg))

    # 3) Import arcpy only after basic arg handling
    import arcpy

    # 4) Validate root exists using arcpy.Exists (as per lab style)
    if not arcpy.Exists(root_path):
        print(f"{root_arg} does not exist.")
        sys.exit(1)

    # 5) Walk the folder tree and list workspaces found in each folder
    found_any = False
    for dirpath, dirnames, filenames in os.walk(root_path):
        arcpy.env.workspace = dirpath

        # List file system folders + geodatabases as "workspaces"
        # (GDBs often show up as folders ending in .gdb)
        wss = arcpy.ListWorkspaces("*", "FileGDB") or []
        wss += arcpy.ListWorkspaces("*", "Folder") or []

        for ws in wss:
            found_any = True
            # ws may be returned as a full path or name depending on env
            # Print full path for clarity:
            if os.path.isabs(ws):
                print(ws)
            else:
                print(os.path.normpath(os.path.join(dirpath, ws)))

    if not found_any:
        print("(No workspaces found)")

if __name__ == "__main__":
    main()
