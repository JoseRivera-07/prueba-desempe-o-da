# Importamos pandas y os
import pandas as pd
import os


from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

engine = create_engine(
    f"postgresql+psycopg2://"
    f"{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)



# Leemos los archivos CSV
dim_tiempo = pd.read_csv("../data/dim_tiempo.csv", encoding="utf-8", encoding_errors="ignore")

dim_producto = pd.read_csv("../data/dim_productos.csv", encoding="utf-8", encoding_errors="ignore")

dim_cliente = pd.read_csv("../data/dim_clientes.csv", encoding="utf-8", encoding_errors="ignore")

dim_ubicacion = pd.read_csv("../data/dim_ubicacion.csv",  encoding="utf-8", encoding_errors="ignore")

fact_ventas = pd.read_csv("../data/fact_ventas.csv",  encoding="utf-8", encoding_errors="ignore")

# Revisamos antes de cargar, para eso imprimimos los encabezados de las tablas tiempo y ventas
# print(dim_tiempo.head())
# print(fact_ventas.head())

# Hacemos la carga a la base de datos:
dim_tiempo.to_sql("dim_tiempo",engine,if_exists="append",index=False)

dim_producto.to_sql("dim_producto",engine,if_exists="append",index=False)

dim_cliente.to_sql("dim_cliente",engine,if_exists="append",index=False)

dim_ubicacion.to_sql("dim_ubicacion",engine,if_exists="append",index=False)

fact_ventas.to_sql("fact_ventas",engine,if_exists="append",index=False)

# Verificamos por consola que las tablas hayan sido creadas
print("Carga completa")