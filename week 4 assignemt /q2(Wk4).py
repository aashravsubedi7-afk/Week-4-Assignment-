# water level data from sensors

sensors = [
    ("Chatara", 2.8),
    ("Tribeni Ghat", 5.4),
    ("Koshi Barrage", 4.1),
    ("Sunsari Bridge", 1.9),
    ("Saptakoshi Camp", 6.0)
]

def check_water_level(location, level):

    # safe condition
    if level < 3:
        return "Safe"

    # warning condition
    elif level <= 5:
        return "Warning - Alert nearby villages"

    # danger condition
    else:
        return "DANGER - Evacuate immediately!"

# check all sensors
for place, level in sensors:

    result = check_water_level(place, level)

    print(place, "(" + str(level) + " m ):", result)