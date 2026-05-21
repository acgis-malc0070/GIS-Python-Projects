import sys

# Check for command-line argument
if len(sys.argv) < 2:
    print("Usage: describe06.py <FeatureClassName>")
    sys.exit(1)

# Delayed import
import arcpy

fc = sys.argv[1]

# Check existence
if not arcpy.Exists(fc):
    print(f"{fc} does not exist.")
    sys.exit(1)

# Describe feature class
desc = arcpy.da.Describe(fc)

# Basic describe output
print(f'{"BaseName":13} {desc["baseName"]}')
print(f'{"CatalogPath":13} {desc["catalogPath"]}')
print(f'{"DataType":13} {desc["dataType"]}')
print()

# Field report header
print(f'{"Field Name":15}{"Field Type":15}{"Length":9}')
print(f'{"-" * 10:15}{"-" * 10:15}{"-" * 6:9}')

# Loop through fields
for field in desc["fields"]:
    name = field.name
    ftype = field.type
    length = field.length

    print(f'{name:15}{ftype:15}{length:>9}')

