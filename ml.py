from sklearn.linear_model import LogisticRegression

    # Load the dataset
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
    
    # Prepare the features and target variable
x=df[["Distance_to_River_km", "Rainfall_mm"]]
y=df["Flood"]
model=LogisticRegression()
model.fit(x,y)
import pickle
with open("flood_model.pkl", "wb") as file:
    pickle.dump(model, file)