import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Perceptron
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Cargar datos
df = pd.read_csv("madrid_clima_5_anios_sintetico.csv")

# Convertimos fecha a variables numéricas
# Codificación cíclica del día del año (senos/cosenos)
df["fecha"] = pd.to_datetime(df["fecha"])
dia_del_anio = df["fecha"].dt.dayofyear
df["fecha_sin"] = np.sin(2 * np.pi * dia_del_anio / 365)
df["fecha_cos"] = np.cos(2 * np.pi * dia_del_anio / 365)

# Objetivo:
# 1 si llueve, 0 si no
df["llueve"] = (df["mm_lluvia"] > 0).astype(int)

# Variables de entrada
X = df[[
    "temperatura",
    "velocidad_viento_m_s",
    "fecha_sin",
    "fecha_cos"
]]

y = df["llueve"]

# Separar entrenamiento y test
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Escalado
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Crear perceptrón
modelo = Perceptron(
    max_iter=1000,
    eta0=0.01,
    random_state=42
)

# Entrenar
print("Comienza a entrenar el modelo")
modelo.fit(X_train_scaled, y_train)

# Predicción
print("Va a lanzar predicciones con los datos de prueba")
y_pred = modelo.predict(X_test_scaled)

# Evaluación
print("Accuracy:", accuracy_score(y_test, y_pred))
print()

print("Matriz de confusión")
print(confusion_matrix(y_test, y_pred))
print()

print("Informe de clasificación")
print(classification_report(y_test, y_pred))


print("Con una temperatura de 7 grados, 2.5  m/s en una fecha 10 de febrero...")
nuevo_dato = pd.DataFrame({
    "temperatura": [-2],
    "velocidad_viento_m_s": [2.5],
    "fecha_sin": [np.sin(2 * np.pi * 41 / 365)],
    "fecha_cos": [np.cos(2 * np.pi * 41 / 365)]
})

# Ahora lo probamos con un dato nuevo
nuevo_dato_scaled = scaler.transform(nuevo_dato)

prediccion = modelo.predict(nuevo_dato_scaled)

if prediccion[0] == 1:
    print("El perceptrón predice lluvia")
else:
    print("El perceptrón predice que no lloverá")