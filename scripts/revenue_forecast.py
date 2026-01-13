# -*- coding: utf-8 -*-

"""
Revenue forcast 
Projet : Customer Revenue Intelligence & Forecasting System 
Author: Rabah Youcef Med Elkhalil

"""

import os
import pandas as pd
from sklearn.linear_model import LinearRegression

BASE_DIR = "C:/Users/ELITEBOOK/Desktop/Data/Customer Revenue Intelligence & Forecasting System"
DATA_PATH = os.path.join(BASE_DIR,"data","processed")
os.makedirs(DATA_PATH,exist_ok=True)

# Charger données nettoyées
df = pd.read_csv(os.path.join(DATA_PATH,"clean_revenue_data.csv"))
df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])

# Agrégation mensuelle
monthly = df.set_index("order_purchase_timestamp").resample("M")["payment_value"].sum().reset_index()
monthly["t"] = range(len(monthly))

# Modèle
X = monthly[["t"]]
y = monthly["payment_value"]
model = LinearRegression()
model.fit(X,y)

# Prévision 6 mois
future_t = range(len(monthly), len(monthly)+6)
future = pd.DataFrame({"t": future_t})
future["predicted_revenue"] = model.predict(future)
last_date = monthly["order_purchase_timestamp"].max()
future["date"] = pd.date_range(start=last_date + pd.offsets.MonthEnd(1), periods=6, freq="M")

# Sauvegarde
future[["date","predicted_revenue"]].to_csv(os.path.join(DATA_PATH,"revenue_forecast.csv"),index=False)
print("revenue_forecast.csv créé avec succès")
