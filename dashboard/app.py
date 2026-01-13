# -*- coding: utf-8 -*-

"""
Dashboard Streamlit
Projet: Customer Revenue Intelligence & Forecasting System
Author: Rabah Youcef Med Elkhalil

"""

import os
import pandas as pd
import streamlit as st
import plotly.express as px


# 1️ Chemin du dossier processed

DATA_DIR = r"C:\Users\ELITEBOOK\Desktop\Data\Customer Revenue Intelligence & Forecasting System\data\processed"

rfm_file = os.path.join(DATA_DIR, "rfm_features.csv")
forecast_file = os.path.join(DATA_DIR, "revenue_forecast.csv")


# 2️ Vérifier que les fichiers existent

if not os.path.exists(rfm_file):
    st.error(f"❌ Fichier manquant: {rfm_file}")
    st.stop()

if not os.path.exists(forecast_file):
    st.error(f"❌ Fichier manquant: {forecast_file}")
    st.stop()


# 3️ Charger les données

rfm = pd.read_csv(rfm_file)
forecast = pd.read_csv(forecast_file)


# 4️ Streamlit interface

st.title("Customer Revenue Intelligence & Forecasting Dashboard 💰")

st.header("RFM Customer Segmentation")
st.dataframe(rfm.head())

# Histogramme Recency
fig_recency = px.histogram(rfm, x="Recency", nbins=20, title="Distribution de Recency")
st.plotly_chart(fig_recency)

# Histogramme Frequency
fig_freq = px.histogram(rfm, x="Frequency", nbins=20, title="Distribution de Frequency")
st.plotly_chart(fig_freq)

# Histogramme Monetary
fig_monetary = px.histogram(rfm, x="Monetary", nbins=20, title="Distribution de Monetary")
st.plotly_chart(fig_monetary)

# ------------------------
st.header("Revenue Forecast")
st.dataframe(forecast.head())

# graphique de prévision
fig_forecast = px.line(forecast, x="date", y="predicted_revenue", title="Prévision du revenu")
st.plotly_chart(fig_forecast)
