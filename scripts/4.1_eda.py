import pandas as pd

# Cargamos el data set
df = pd.read_csv(
   "../data/sales_data_sample.csv",
   encoding="utf-8",
   encoding_errors="ignore"
)
# Dimensiones del dataset
print("=" * 50)
print(f"SHAPE: {df.shape[0]} filas x {df.shape[1]} columnas")

# Tipo de dato por columna
print("\nTIPOS DE DATOS POR COLUMNA:")
print(f"{df.dtypes}")

# Porcentaje de nulos por columna
print("\nPORCENTAJE DE NULOS POR COLUMNA:")
nulos = (df.isnull().sum() / len(df) *100).round(2)
print(nulos[nulos >0])
print("=" * 50)