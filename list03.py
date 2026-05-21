# list03.py
import os
import sys

VALID_TYPES = {"Point", "Polyline", "Polygon"}

def print_usage() -> None:
    print("Usage:  list03.py <workspace> <Point|Polyline|Polygon>")

def main() -> None:
    # 1) Validate args BEFORE importing arcpy (delayed import)
    if len(sys.argv) < 3:
        print_usage()
        sys.exit(1)

    workspace_arg = sys.argv[1]
    feature_type_arg = sys.argv[2]

    if feature_type_arg not in VALID_TYPES:
        print_usage()
        sys.exit(1)

    # 2) Resolve workspace path (relative to script if not absolute)
    script_folder = os.path.dirname(os.path.abspath(__file__))
    if os.path.isabs(workspace_arg):
        workspace_path = os.path.normpath(workspace_arg)
    else:
        workspace_path = os.path.normpath(os.path.join(script_folder, workspace_arg))

    # 3) Import arcpy only after args are confirmed valid
    import arcpy

    # 4) Validate workspace exists using arcpy.Exists
    if not arcpy.Exists(workspace_path):
        print(f"{workspace_arg} does not exist.")
        sys.exit(1)

    arcpy.env.workspace = workspace_path

    # 5) List + filter by feature type
    fcs = arcpy.ListFeatureClasses(feature_type=feature_type_arg)

    if not fcs:
        print(f"(No {feature_type_arg} feature classes found)")
        return

    for fc in fcs:
        print(fc)

if __name__ == "__main__":
    main()
