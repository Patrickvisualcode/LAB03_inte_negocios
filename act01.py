import pandas as pd
import numpy as np

data = pd.DataFrame({
    'x1': [1, 2, 3, 4, 5, 6],
    'x2': [1, 2, 3, 1, 2, 7],
    'x3': [32, 30, np.nan, np.nan, 27, 44],
    'x4': [102, 121, 343, np.nan, 121, 125]
})

print("Data original:")
print(data)

# Imputación por media
mean_imputed = data.copy()
for col in ['x3','x4']:
    mean_val = mean_imputed[col].mean(skipna=True)
    mean_imputed[col] = mean_imputed[col].fillna(mean_val)
print("\nImputación por MEDIA:")
print(mean_imputed)

mode_imputed = data.copy()
for col in mode_imputed.columns:
    modes = mode_imputed[col].mode(dropna=True)
    fill = modes.iloc[0] if len(modes)>0 else np.nan
    mode_imputed[col] = mode_imputed[col].fillna(fill)
print("\nImputación por MODA (primera moda):")
print(mode_imputed)
