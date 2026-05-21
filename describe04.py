import sys

# Check for command-line argument FIRST
if len(sys.argv) < 2:
    print("Usage: describe04.py <FeatureClassName>")
    sys.exit(1)

# Delayed import of arcpy
import arcpy

# Feature class passed from command line
fc = sys.argv[1]

# arcpy.da.Describe returns a dictionary
desc = arcpy.da.Describe(fc)

print(f'{"BaseName":13} {desc["baseName"]}')
print(f'{"CatalogPath":13} {desc["catalogPath"]}')
print(f'{"DataType":13} {desc["dataType"]}')
