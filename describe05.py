import sys

# Check for command-line argument
if len(sys.argv) < 2:
    print("Usage: describe05.py <FeatureClassName>")
    sys.exit(1)

# Delayed import
import arcpy

# Feature class from command line
fc = sys.argv[1]

# Check if feature class exists
if not arcpy.Exists(fc):
    print(f"{fc} does not exist.")
    sys.exit(1)

# Describe using arcpy.da.Describe
desc = arcpy.da.Describe(fc)

print(f'{"BaseName":13} {desc["baseName"]}')
print(f'{"CatalogPath":13} {desc["catalogPath"]}')
print(f'{"DataType":13} {desc["dataType"]}')
