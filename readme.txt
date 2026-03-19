# 🌊 Flood Prediction & Alert System

## 🚀 Overview

This project is an AI-powered flood prediction and alert system that analyzes real-time weather data and geographical factors to predict flood risk in specific areas.

It combines **machine learning**, **weather APIs**, and **geospatial data** to provide early warnings and improve disaster preparedness.

---

## 💡 Problem Statement

Floods cause major damage due to:

* Lack of real-time localized alerts
* Poor prediction at area level
* Delay in communication to affected people

This system aims to provide **area-specific flood predictions and alerts**.

---

## 🧠 Solution

The system:

* Stores area-wise geographical data (latitude, longitude, river distance)
* Fetches real-time rainfall using a weather API
* Uses a Logistic Regression model to predict flood risk
* Alerts users in affected areas (extendable to SMS notifications)

---

## ⚙️ Tech Stack

* Python
* SQLite (Database)
* Scikit-learn (Machine Learning)
* OpenWeatherMap API (Real-time data)
* Pandas

---

## 🔄 System Workflow

1. User inputs area name
2. System fetches latitude & longitude from database
3. Retrieves real-time rainfall from API
4. Uses trained ML model to predict flood risk
5. Outputs alert (can be extended to SMS notifications)

---

## 📊 Features Used in Model

* Rainfall (mm)
* Distance to nearest river (km)

---

## 📁 Project Structure

```
project/
│── data.db
│── model.py
│── predict.py
│── weather.py
│── main.py
│── chennai_flood_sample.csv
```

---

## ▶️ How to Run

```
pip install pandas scikit-learn requests
python main.py
```

---

## 📍 Current Scope

This project is currently designed and tested for the following specific areas in Chennai:

* T Nagar

* Adyar

* Anna Nagar

* Velachery

* Uses nearby major rivers such as:

  * Adyar River
  * Cooum River

* Distance to river is manually calculated and stored for these areas

⚠️ Note:
This system works only for the above 4 areas as part of a prototype demonstration.

---

## 🚧 Limitations

* Only 4 selected Chennai areas are included
* Limited number of rivers considered
* Uses simplified features (rainfall + river distance)
* Dataset is sample-based, not large real-world data

---

## 🔮 Future Improvements

* Expand to all Chennai zones and other cities
* Include lakes, drainage systems, and more rivers
* Integrate real-time river water level APIs
* Use advanced ML models (Random Forest, XGBoost)
* Add SMS alert system (Twilio/Fast2SMS)
* Build a web/mobile application

---

## 🌍 Impact

This system can help:

* Provide early flood warnings
* Reduce damage and risk
* Assist rescue teams and NGOs
* Improve disaster management systems

---

## 👨‍💻 Author

Manoj Kumar

---

## ⭐ One-Line Pitch

AI-based flood prediction system using real-time weather data and machine learning to alert vulnerable areas.
