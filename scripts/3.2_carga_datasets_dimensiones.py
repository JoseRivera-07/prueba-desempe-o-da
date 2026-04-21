import csv

# Abrimos el archivo CSV en modo lectura con codificación UTF-8 (La codificación nos ayuda a evitar problemas con caracteres especiales)

with open("../data/sales_data_limpio.csv", "r", encoding="utf-8", errors="ignore") as archivo:

    lector = csv.DictReader(archivo)

    datos = list(lector)

print(f"Registros cargados: {len(datos)}")


# Creación de la dimensión tiempo
dim_tiempo = []
fechas_vistas = set()

for r in datos:

    fecha = r["ORDERDATE"]

    if fecha not in fechas_vistas:

        fechas_vistas.add(fecha)

        dim_tiempo.append({
            "date_key": len(dim_tiempo)+1,
            "fecha": fecha,
            "mes": r["MONTH_ID"],
            "trimestre": r["QTR_ID"],
            "anio": r["YEAR_ID"]
        })

# Guardado
with open("../data/dim_tiempo.csv","w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=dim_tiempo[0].keys())
    writer.writeheader()
    writer.writerows(dim_tiempo)
print("Registros cargados")


# Creamos la dimensión Producto
dim_producto=[]
productos_vistos=set()

for r in datos:

    codigo = r["PRODUCTCODE"]

    if codigo not in productos_vistos:

        productos_vistos.add(codigo)

        dim_producto.append({
            "product_key": len(dim_producto)+1,
            "product_code": codigo,
            "product_line": r["PRODUCTLINE"],
            "msrp": r["MSRP"]
        })

# Guardado
with open("../data/dim_productos.csv","w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=dim_producto[0].keys())
    writer.writeheader()
    writer.writerows(dim_producto)

# Creamos la dimensión Clientes
dim_cliente=[]
clientes_vistos=set()

for r in datos:

    cliente=r["CUSTOMERNAME"]

    if cliente not in clientes_vistos:

        clientes_vistos.add(cliente)

        dim_cliente.append({
            "customer_key":len(dim_cliente)+1,
            "customer_name":cliente,
            "deal_size":r["DEALSIZE"]
        })

# Guardado
with open("../data/dim_clientes.csv","w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=dim_cliente[0].keys())
    writer.writeheader()
    writer.writerows(dim_cliente)

# Creamos la dimensión Ubicación
dim_ubicacion=[]
ubicaciones_vistas=set()

for r in datos:

    ubicacion=(r["CITY"],r["STATE"],r["COUNTRY"])

    if ubicacion not in ubicaciones_vistas:

        ubicaciones_vistas.add(ubicacion)

        dim_ubicacion.append({
            "location_key":len(dim_ubicacion)+1,
            "city":r["CITY"],
            "state":r["STATE"],
            "country":r["COUNTRY"],
            "territory":r["TERRITORY"]
        })

# Guardado
with open("../data/dim_ubicacion.csv","w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=dim_ubicacion[0].keys())
    writer.writeheader()
    writer.writerows(dim_ubicacion)



# Crear diccionarios para buscar claves

# Necesitamos convertir:

# PRODUCTCODE -> product_key
# CUSTOMERNAME -> customer_key
# etc.

map_fecha = {
    d["fecha"]:d["date_key"]
    for d in dim_tiempo
}

map_producto = {
    d["product_code"]:d["product_key"]
    for d in dim_producto
}

map_cliente = {
    d["customer_name"]:d["customer_key"]
    for d in dim_cliente
}

map_ubicacion = {
    (d["city"],d["state"],d["country"]):d["location_key"]
    for d in dim_ubicacion
}

# Creamos fact_ventas
fact_ventas=[]

for r in datos:

    fact_ventas.append({

        "date_key":
        map_fecha[r["ORDERDATE"]],

        "product_key":
        map_producto[r["PRODUCTCODE"]],

        "customer_key":
        map_cliente[r["CUSTOMERNAME"]],

        "location_key":
        map_ubicacion[
            (
              r["CITY"],
              r["STATE"],
              r["COUNTRY"]
            )
        ],

        "sales":r["SALES"],
        "quantity_ordered":r["QUANTITYORDERED"],
        "price_each":r["PRICEEACH"]

    })

#Guardamos fact_ventas
with open("../data/fact_ventas.csv","w",encoding="utf-8",newline="") as f:

    writer=csv.DictWriter(
        f,
        fieldnames=fact_ventas[0].keys()
    )

    writer.writeheader()
    writer.writerows(fact_ventas)