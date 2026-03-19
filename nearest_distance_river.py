import csv
import sqlite3
import math
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in km
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c
# Connect to database
con = sqlite3.connect('data.db')
cur = con.cursor()

cur.execute("SELECT name, lat, lon FROM area")
areas = cur.fetchall()

cur.execute("SELECT name, lat, lon FROM river")
rivers = cur.fetchall()
with open("area_nearest_river.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Area", "Nearest River", "Distance_km"])  # CSV header

    for area_name, area_lat, area_lon in areas:
        nearest_river = None
        min_dist = float('inf')
        for river_name, river_lat, river_lon in rivers:
            dist = haversine(area_lat, area_lon, river_lat, river_lon)
            if dist < min_dist:
                min_dist = dist
                nearest_river = river_name
        writer.writerow([area_name, nearest_river, round(min_dist, 2)])

print("CSV created successfully!")