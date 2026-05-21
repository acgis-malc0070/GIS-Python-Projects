
# list01.py
import arcpy
import os

def main() -> None:
    script_folder = os.path.dirname(os.path.abspath(__file__))

    workspace = os.path.normpath(
        os.path.join(
            script_folder,
            "..", "..", "..", "..",      # <-- FOUR levels up to C:\acgis\gis4207
            "data",
            "week 5 data",
            "SanFrancisco"
        )
    )

    print("Workspace:", workspace)

    if not os.path.exists(workspace):
        raise FileNotFoundError(f"Workspace not found: {workspace}")

    arcpy.env.workspace = workspace

    fcs = arcpy.ListFeatureClasses()
    if not fcs:
        print("(No feature classes found)")
        return

    for fc in fcs:
        print(fc)

if __name__ == "__main__":
    main()

