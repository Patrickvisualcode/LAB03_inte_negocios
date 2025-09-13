import pandas as pd
import numpy as np

INPUT = "data_wine_missing-1.csv"
OUTPUT = "data_wine_missing_imputada_media.csv"

df = pd.read_csv(INPUT)
print("Leído:", INPUT)
print("Tamaño (filas, columnas):", df.shape)

print("\n--- Primeras filas ---")
print(df.head())

na_counts = df.isna().sum()
print("\n--- Valores faltantes por columna ---")
print(na_counts)

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
print("\nColumnas numéricas:", numeric_cols)
means = df[numeric_cols].mean(skipna=True)
print("\nMedias (ignorando NaN):")
print(means)

# Imputar por la media (Solo en columnas numéricas)
df_imputed = df.copy()
for col in numeric_cols:
    df_imputed[col] = df_imputed[col].fillna(means[col])

df_imputed.to_csv(OUTPUT, index=False)
print(f"\nArchivo guardado: {OUTPUT}")

print("\n--- Primeras filas (imputado) ---")
print(df_imputed.head())
