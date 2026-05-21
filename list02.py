# list02.py
import os
import sys

def print_usage() -> None:
    print("Usage:  list02.py <workspace>")

def main() -> None:
    # 1) Check args BEFORE importing arcpy (delayed import)
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    workspace_arg = sys.argv[1]

    # 2) If they passed a relative path, make it relative to the script folder
    script_folder = os.path.dirname(os.path.abspath(__file__))
    workspace_path = workspace_arg

    if not os.path.isabs(workspace_arg):
        workspace_path = os.path.normpath(os.path.join(script_folder, workspace_arg))
    else:
        workspace_path = os.path.normpath(workspace_arg)

    # 3) Now import arcpy (delayed import)
    import arcpy

    # 4) Validate workspace using arcpy.Exists (lab requirement style)
    if not arcpy.Exists(workspace_path):
        print(f"{workspace_arg} does not exist.")
        sys.exit(1)

    arcpy.env.workspace = workspace_path

    fcs = arcpy.ListFeatureClasses()
    if not fcs:
        print("(No feature classes found)")
        return

    for fc in fcs:
        print(fc)

if __name__ == "__main__":
    main()
