import sys
import arcpy

# If no feature class is passed in, show usage and stop
if len(sys.argv) < 2:
    print("Usage: describe03.py <FeatureClassName>")
    sys.exit(1)

# Get the feature class from the command line
fc = sys.argv[1]

# Use arcpy.da.Describe (returns a dictionary)
desc = arcpy.da.Describe(fc)

print(f'{"BaseName":13} {desc["baseName"]}')
print(f'{"CatalogPath":13} {desc["catalogPath"]}')
print(f'{"DataType":13} {desc["dataType"]}')
