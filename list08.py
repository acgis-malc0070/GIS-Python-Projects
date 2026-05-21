# list08.py
import os
import sys

VALID_TYPES = {"Point", "Polyline", "Polygon"}

def print_usage() -> None:
    print("     Usage: list08.py <root_folder> <Point|Polyline|Polygon|> <out_file_name>")

def main() -> None:
    # Args: root_folder, datatype, out_file_name
    if len(sys.argv) < 4:
        print_usage()
        sys.exit(1)

    root_folder = sys.argv[1]
    datatype = sys.argv[2]
    out_file_name = sys.argv[3]

    # Check root_folder exists BEFORE importing arcpy
    if not os.path.exists(root_folder):
        print(f"{root_folder} does not exist.")
        sys.exit(1)

    # Check datatype valid BEFORE importing arcpy
    if datatype not in VALID_TYPES:
        print_usage()
        sys.exit(1)

    # Resolve output path (if relative, save relative to script folder)
    script_folder = os.path.dirname(os.path.abspath(__file__))
    if os.path.isabs(out_file_name):
        out_path = os.path.normpath(out_file_name)
    else:
        out_path = os.path.normpath(os.path.join(script_folder, out_file_name))

    # Delayed import (only after validation)
    import arcpy

    # Write output
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"{datatype} feature classes in and below {root_folder}\n")

        # Walk the tree using arcpy.da.Walk
        for dirpath, dirnames, filenames in arcpy.da.Walk(
            root_folder,
            datatype="FeatureClass",
            type=datatype
        ):
            for fc in filenames:
                full_fc_path = os.path.join(dirpath, fc)
                f.write(full_fc_path + "\n")

    print(f"Wrote: {out_path}")

if __name__ == "__main__":
    main()
