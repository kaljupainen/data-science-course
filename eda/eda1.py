import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

url = "https://raw.githubusercontent.com/lorey/list-of-countries/master/csv/countries.csv"
df = pd.read_csv(url, sep=';', encoding='utf-8')
print(df.head())
print(df.info())
print(df.describe())
print(df.columns)

# ¿Hay correlación entre columnas numéricas?
numeric_cols = df.select_dtypes(include=[np.number]).columns
corr = df[numeric_cols].corr()
print(corr)
sm.graphics.plot_corr(corr, xnames=list(corr.columns))
plt.show()