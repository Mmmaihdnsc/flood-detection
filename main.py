import pickle
import pandas as pd

with open("flood_model.pkl", "rb") as file:
    model = pickle.load(file)


import sqlite3
con = sqlite3.connect('data.db')
cur = con.cursor()
cur.execute('''select name from area''')
areas = cur.fetchall()

import csv
def dist(area):
    with open("area_nearest_river.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            if row[0]==area:
                return float(row[2])


import sqlite3 
def predict_model(area):
    con = sqlite3.connect('data.db')
    cur = con.cursor()
    cur.execute('''select name, lat, lon from area where name=?''', (area,))
    area_data = cur.fetchone()
    cur.execute
    return area_data


import requests
api="d49769af304c6a20f24dec3b6c733e33"
def main_ml(area):
    area_data=predict_model(area)
    if area_data:
        lat, lon = area_data[1], area_data[2]
        # Fetch rainfall data from OpenWeatherMap API
        url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            rainfall_mm = data['rain']['1h'] if 'rain' in data and '1h' in data['rain'] else 0
            distance_to_river_km = dist(area)
            features = [[distance_to_river_km, rainfall_mm]]
            prediction = model.predict(features)
            return "Flood" if prediction[0] == 1 else "No Flood"
        else:
            return "Error fetching weather data"
    else:
        return "Area not found in database"
x=[]
for i in areas:

    if main_ml(i[0])=="Flood":
        x.append(i[0]) 
if x==[]:
    print("No areas predicted to be flooded.")
