# describe01.py
import arcpy
import os

def main() -> None:
    script_folder = os.path.dirname(os.path.abspath(__file__))

    shp_path = os.path.normpath(
        os.path.join(
            script_folder,
            "..", "..", "..", "..",          # up to C:\acgis
            "gis4207", "data", "Canada",
            "province.shp"
        )
    )

    print("Using:", shp_path)

    if not os.path.exists(shp_path):
        raise FileNotFoundError(f"Could not find: {shp_path}")

    desc = arcpy.Describe(shp_path)

    print(f"BaseName: {desc.baseName}")
    print(f"CatalogPath: {desc.catalogPath}")
    print(f"DataType: {desc.dataType}")

if __name__ == "__main__":
    main()
