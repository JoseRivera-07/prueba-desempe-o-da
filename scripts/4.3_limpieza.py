# importamos la librería de pandas
import pandas as pd

# Cargamos dataset original
df = pd.read_csv(
   "../data/sales_data_sample.csv",
   encoding="utf-8",
   encoding_errors="ignore"
)

# Eliminamos columnas descartadas en el análisis EDA (4.2_eda_reporte)
columnas_eliminar = [
   "ADDRESSLINE2",
   "PHONE",
   "CONTACTFIRSTNAME",
   "CONTACTLASTNAME",
   "ORDERLINENUMBER"
]

df = df.drop(columns=columnas_eliminar)

# Convertimos a fecha 
df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"])

# Manejo de nulos
df["TERRITORY"] = df["TERRITORY"].fillna("Unknown")

# Validación de duplicados
df = df.drop_duplicates()

# Exportamos CSV limpio
df.to_csv(
   "../data/sales_data_limpio.csv",
   index=False
)