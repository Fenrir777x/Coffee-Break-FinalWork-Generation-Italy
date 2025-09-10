# Modules to import:
import pandas as pd
from geopy.geocoders import Nominatim
import csv
import numpy as np

geoloc = Nominatim(user_agent="geoapiExercises")

df_coffee = pd.read_csv("../dataset/Dataset/coffe_review_experts/coffee_analysis.csv")
df_coffee.drop(["origin_1", "origin_2"], inplace=True,  axis="columns")

df_simplified = pd.read_csv("../dataset/Dataset/coffe_review_experts/simplified_coffee.csv")
df_simplified.drop("review", inplace=True, axis="columns")

df = df_simplified.merge(df_coffee, how="inner", on=["name", "roaster", "roast", "loc_country", "100g_USD", "rating", "review_date"])

df.rename(index={i: i + 1 for i in range(len(df))}, inplace=True)

df.to_csv("tipi_caffe.csv", index_label="coffee_id")
