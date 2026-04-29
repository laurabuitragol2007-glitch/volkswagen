import pandas as pd
import json

df = pd.read_csv('Base pors VW 2.csv', sep=';', encoding='latin1', low_memory=False)
df.columns = [c.strip().replace('\ufeff', '') for c in df.columns]

year_col = df.columns[14]

# Ensure Total_Inversion and Total_Insercion are numeric
df['Total_Inversion'] = pd.to_numeric(df['Total_Inversion'].astype(str).str.replace('.', '').str.replace(',', '.'), errors='coerce')
df['Total_Insercion'] = pd.to_numeric(df['Total_Insercion'].astype(str).str.replace('.', '').str.replace(',', '.'), errors='coerce')

vw_brands = df[df['Marca'].str.contains('VOLKSWAGEN', case=False, na=False)]['Marca'].unique()
vw = df[df['Marca'].isin(vw_brands)]

data = {}

# 1. Inversion by Year
by_year = vw.groupby(year_col)['Total_Inversion'].sum().sort_index()
data['year'] = {'labels': by_year.index.astype(str).tolist(), 'data': by_year.tolist()}

# 2. Inversion by Month
by_month = vw.groupby('Mes')['Total_Inversion'].sum().sort_index()
data['month'] = {'labels': by_month.index.astype(str).tolist(), 'data': by_month.tolist()}

# 3. Anunciantes
by_anun = vw.groupby('Anunciante')['Total_Inversion'].sum().sort_values(ascending=False).head(5)
data['anunciante'] = {'labels': by_anun.index.astype(str).tolist(), 'data': by_anun.tolist()}

# 4. Cadena Editorial (Medios específicos)
by_cadena = vw.groupby('Cadena_Editorial')['Total_Inversion'].sum().sort_values(ascending=False).head(5)
data['cadena'] = {'labels': by_cadena.index.astype(str).tolist(), 'data': by_cadena.tolist()}

# 5. Region
by_region = vw.groupby('REGION')['Total_Inversion'].sum().sort_values(ascending=False).head(5)
data['region'] = {'labels': by_region.index.astype(str).tolist(), 'data': by_region.tolist()}

# 6. Inserciones vs Inversion por Categoria
cat_ins_inv = vw.groupby('Categoria')[['Total_Inversion', 'Total_Insercion']].sum().sort_values(by='Total_Inversion', ascending=False).head(5)
data['ins_inv'] = {
    'labels': cat_ins_inv.index.astype(str).tolist(),
    'inversion': cat_ins_inv['Total_Inversion'].tolist(),
    'insercion': cat_ins_inv['Total_Insercion'].tolist()
}

with open('data_extracted.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)
print("Data extracted successfully to data_extracted.json")
