import pandas as pd

data = {
    "Area": ["T Nagar","Adyar","Anna Nagar","Velachery","Mylapore","Nungambakkam","Guindy","Royapettah"],
    "Lat": [13.0405,13.0094,13.0960,12.9860,13.0300,13.0600,13.0100,13.0500],
    "Lon": [80.2360,80.2613,80.2070,80.2120,80.2700,80.2300,80.2100,80.2610],
    "Distance_to_River_km": [6.1,0.5,7.2,5.9,1.2,5.5,3.0,1.0],
    "Rainfall_mm": [55,80,20,60,75,40,65,85],
    "Flood": [0,1,0,1,1,0,1,1]
}

df = pd.DataFrame(data)
df.to_csv("chennai_flood_sample.csv", index=False)
print("Dataset saved as chennai_flood_sample.csv")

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

from sklearn.linear_model import LogisticRegression

    # Load the dataset
    
    
    # Prepare the features and target variable
x=df[["Distance_to_River_km", "Rainfall_mm"]]
y=df["Flood"]
model=LogisticRegression()
model.fit(x,y)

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
x=input("Enter area name: ")
result=main_ml(x)   
print(f"Prediction for {x}: {result}")
