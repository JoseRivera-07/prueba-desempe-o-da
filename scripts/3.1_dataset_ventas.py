# Importamos el módulo CSV para manejar archivos csv
import csv

# Abrimos el archivo CSV en modo lectura con codificación UTF-8 (La codificación nos ayuda a evitar problemas con caracteres especiales)
with open("../data/sales_data_sample.csv", "r", encoding="utf-8", errors="ignore") as archivo:

    # Creamos un lector de diccionarios para mapear cada fila a un diccionario
    # DictReader usa la primera fila como claves para los diccionarios
    lector = csv.DictReader(archivo)

    # Convertimos el lector a una lista de diccionários para acceso aleatorio
    datos = list(lector)

print("")
print("=============================================")

# Imprimimos el total de registros cargados
# len(datos) nos cuenta el numero de filas leídas
print(f"Total de registros cargados: {len(datos)}")

# Mostramos un ejemplo del primer registro para verificar la estructura del CSV
print(f"Ejemplo del primer registro: {datos[0]}")
print("=============================================")
print("")

# Acumulador de registros que fallaron
registros_fallidos = 0

def convertir_priceeach(registro):
    global registros_fallidos
    try:
        return float(registro["PRICEEACH"])
    
    except (ValueError, KeyError):
        registros_fallidos += 1
        return 0.0

# Comprensión de listas: convierte y suma en una sola linea
total_ventas = sum([convertir_priceeach(r) for r in datos])
print("")
print("")
print("============================================================")
print(f"Total de ventas: ${total_ventas:,.2f}")
print(f"Registros que fallaron la conversión: {registros_fallidos}")
print("============================================================")
print("")
print("")

