import pandas as pd

# Load data
df = pd.read_csv('Base pors VW 2.csv', sep=';', encoding='latin1', low_memory=False)
df.columns = [c.strip() for c in df.columns]

# Ensure Total_Inversion is numeric
if df['Total_Inversion'].dtype == object:
    df['Total_Inversion'] = df['Total_Inversion'].str.replace(',', '.').astype(float)

print("Total rows:", len(df))

# Find VW name
vw_brands = df[df['Marca'].str.contains('VOLKSWAGEN', case=False, na=False)]['Marca'].unique()
print("VW Brands:", vw_brands)

vw_data = df[df['Marca'].isin(vw_brands)]
print("VW total rows:", len(vw_data))

print("\n--- VW Investment Analysis ---")
print("Total Investment VW:", vw_data['Total_Inversion'].sum())

print("\nVW Investment by Medium:")
print(vw_data.groupby('﻿Medio')['Total_Inversion'].sum().sort_values(ascending=False))

print("\nVW Investment by Category:")
print(vw_data.groupby('Categoria')['Total_Inversion'].sum().sort_values(ascending=False))

print("\nVW Top Products:")
print(vw_data.groupby('Producto')['Total_Inversion'].sum().sort_values(ascending=False).head(5))

print("\n--- Market Context ---")
print("Top 10 Brands Overall Investment:")
print(df.groupby('Marca')['Total_Inversion'].sum().sort_values(ascending=False).head(10))

print("\nOverall Investment by Category (Top 5):")
print(df.groupby('Categoria')['Total_Inversion'].sum().sort_values(ascending=False).head(5))

print("\nOverall Investment by Medium:")
print(df.groupby('﻿Medio')['Total_Inversion'].sum().sort_values(ascending=False))
