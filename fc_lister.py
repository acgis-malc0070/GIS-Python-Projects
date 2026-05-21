import os
import sys
import arcpy


_shp_types = ['Point', 'Polyline', 'Polygon']


def main():
    root_folder = arcpy.GetParameterAsText(0)
    shp_type = arcpy.GetParameterAsText(1)
    out_filename = arcpy.GetParameterAsText(2)


    if not os.path.exists(root_folder):
        arcpy.AddMessage(f"{root_folder} does not exist.")
        

    if not shp_type in _shp_types:
        arcpy.AddMessage(f'{shp_type} is not valid.')
        arcpy.AddMessage('Must be one of Point, Polyline, or Polygon')
        

    msg = f'Writing {shp_type} feature class names '
    msg += f'under {root_folder} to {out_filename} ...'
    arcpy.AddMessage(msg)
    with open(out_filename, 'w') as outfile:
        walk = arcpy.da.Walk(root_folder, datatype="FeatureClass", type=shp_type)
        for ws, _, fc_list in walk:
            for fc in fc_list:
                arcpy.AddMessage(os.path.join(os.path.abspath(ws), fc))
                outfile.write(os.path.join(os.path.abspath(ws), fc) + '\n')
    arcpy.AddMessage('Done')


if __name__ == '__main__':
    main()
