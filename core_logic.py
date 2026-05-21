readings = [10.5, "ERROR", 12.7, "None", 15.2, -999, 18.0]

clean_readings = [0 if i == -999 else i for i in readings if not isinstance(i, str)]

print(clean_readings)