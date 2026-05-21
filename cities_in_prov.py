import arcpy

prov_codes = ['BC', 'AB', 'SK', 'MB', 'ON', 'QC', 'NB', 
              'PE', 'NS', 'NL', 'YT', 'NT', 'NU']
                    
    
def main():

    fc = arcpy.GetParameterAsText(0)
    prov_field_name = arcpy.GetParameterAsText(1)
    prov = arcpy.GetParameterAsText(2)
    
    if prov not in prov_codes:
        arcpy.AddMessage (f'Invalid prov. Must be one of {", ".join(prov_codes)}')
        return 
    
    prov_field = arcpy.AddFieldDelimiters(fc, prov_field_name)

    wc = f"{prov_field}='{prov}'"
    
    arcpy.AddMessage ('Name,Prov,Longitude,Latitude')

    with arcpy.da.SearchCursor(fc, 
                               ['Name', prov_field_name, 'SHAPE@XY'], 
                               where_clause=wc) as cursor:
        count = 0
        for row in cursor:
            count += 1
            name = row[0]
            prov = row[1]
            longitude = row[2][0]
            latitude = row[2][1]
            arcpy.AddMessage (f'{name},{prov},{longitude},{latitude}')
        arcpy.AddMessage (f'There are {count} cities in the above list')


if __name__ == '__main__':
    main()