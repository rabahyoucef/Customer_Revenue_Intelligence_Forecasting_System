# -*- coding: utf-8 -*-
"""
Created on Jan 2025
Author: Rabah Youcef Med Elkhalil
Projet : Customer Revenue Intelligence & Forecasting System

"""

import pandas as pd
import os

BASE_DIR = "C:/Users/ELITEBOOK/Desktop/Data/Customer Revenue Intelligence & Forecasting System"
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
os.makedirs(PROCESSED_DIR, exist_ok=True)


# CHARGER DATASETS

customers = pd.read_csv(os.path.join(RAW_DIR,"olist_customers_dataset.csv"))
geo = pd.read_csv(os.path.join(RAW_DIR,"olist_geolocation_dataset.csv"))
order_items = pd.read_csv(os.path.join(RAW_DIR,"olist_order_items_dataset.csv"))
order_items["shipping_limit_date"] = pd.to_datetime(order_items["shipping_limit_date"])
order_payments = pd.read_csv(os.path.join(RAW_DIR,"olist_order_payments_dataset.csv"))
payments_agg = order_payments.groupby("order_id", as_index=False)["payment_value"].sum()
order_reviews = pd.read_csv(os.path.join(RAW_DIR,"olist_order_reviews_dataset.csv"))
order_reviews = order_reviews[["order_id","review_score"]]
order = pd.read_csv(os.path.join(RAW_DIR,"olist_orders_dataset.csv"))
order["order_purchase_timestamp"] = pd.to_datetime(order["order_purchase_timestamp"])
order = order[order["order_status"]=="delivered"]
products = pd.read_csv(os.path.join(RAW_DIR,"olist_products_dataset.csv"))
products["product_category_name"] = products["product_category_name"].fillna("unknown")
for col in ["product_weight_g","product_length_cm","product_height_cm","product_width_cm"]:
    products[col] = products[col].fillna(products[col].median())
sellers = pd.read_csv(os.path.join(RAW_DIR,"olist_sellers_dataset.csv"))


# TABLE PRINCIPALE

df = (order
      .merge(payments_agg,on="order_id",how="left")
      .merge(customers,on="customer_id",how="left"))

# Dates manquantes
for col in ["order_approved_at","order_delivered_carrier_date","order_delivered_customer_date","order_estimated_delivery_date"]:
    df[col] = pd.to_datetime(df[col],errors="coerce")

median_approval_delay = (df["order_approved_at"] - df["order_purchase_timestamp"]).median()
df["order_approved_at"].fillna(df["order_purchase_timestamp"] + median_approval_delay, inplace=True)

median_carrier_delay = (df["order_delivered_carrier_date"] - df["order_approved_at"]).median()
df["order_delivered_carrier_date"].fillna(df["order_approved_at"] + median_carrier_delay, inplace=True)

median_customer_delay = (df["order_delivered_customer_date"] - df["order_delivered_carrier_date"]).median()
df["order_delivered_customer_date"].fillna(df["order_delivered_carrier_date"] + median_customer_delay, inplace=True)

df["payment_value"].fillna(df["payment_value"].median(), inplace=True)


# FEATURE ENGINEERING

df["order_purchase_date"] = df["order_purchase_timestamp"].dt.date
df["order_month"] = df["order_purchase_timestamp"].dt.to_period("M")
df["order_week"] = df["order_purchase_timestamp"].dt.isocalendar().week
df["order_dayofweek"] = df["order_purchase_timestamp"].dt.dayofweek
df["order_hour"] = df["order_purchase_timestamp"].dt.hour

# RFM
snapshot_date = df["order_purchase_timestamp"].max() + pd.Timedelta(days=1)
rfm = df.groupby("customer_unique_id").agg({
    "order_purchase_timestamp": lambda x: (snapshot_date - x.max()).days,
    "order_id": "count",
    "payment_value": "sum"
}).reset_index()
rfm.columns = ["customer_unique_id","Recency","Frequency","Monetary"]


# DELAIS

df["delivery_delay"] = (df["order_delivered_customer_date"] - df["order_estimated_delivery_date"]).dt.days
df["processing_delay"] = (df["order_delivered_carrier_date"] - df["order_approved_at"]).dt.days


# SAUVEGARDE

df.to_csv(os.path.join(PROCESSED_DIR,"clean_revenue_data.csv"),index=False)
rfm.to_csv(os.path.join(PROCESSED_DIR,"rfm_features.csv"),index=False)

print("Data processing terminé et fichiers sauvegardés")
