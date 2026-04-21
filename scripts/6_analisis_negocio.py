"""
ANÁLISIS DE PREGUNTAS DE NEGOCIO
=================================
Script que responde a las preguntas de negocio requeridas para el dashboard.
Utiliza el modelo estrella en PostgreSQL para análisis descriptivo, diagnóstico,
analítico y de decisión.
"""

import pandas as pd
import psycopg2
from dotenv import load_dotenv
import os
import warnings
warnings.filterwarnings("ignore")

# Cargar variables de entorno
load_dotenv("../.env")

# Conexión a PostgreSQL
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

print("Conexión exitosa a PostgreSQL")

# Verificar que las tablas tienen datos
query_check = """
    SELECT
        (SELECT COUNT(*) FROM fact_ventas)  AS fact_ventas,
        (SELECT COUNT(*) FROM dim_producto) AS dim_producto,
        (SELECT COUNT(*) FROM dim_tiempo)   AS dim_tiempo,
        (SELECT COUNT(*) FROM dim_cliente)  AS dim_cliente,
        (SELECT COUNT(*) FROM dim_ubicacion) AS dim_ubicacion
"""
df_check = pd.read_sql(query_check, conn)
print("\nRegistros por tabla:")
print(df_check)
print("=" * 80)

# =============================================================================
# 5.1 NIVEL DESCRIPTIVO
# =============================================================================

print("\n" + "=" * 80)
print("5.1 NIVEL DESCRIPTIVO")
print("=" * 80)

# 1. ¿Cómo han evolucionado las ventas en el tiempo?
print("\n1. EVOLUCIÓN DE VENTAS EN EL TIEMPO")
print("-" * 50)

query_evolucion_ventas = """
    SELECT
        t.anio,
        t.mes,
        t.trimestre,
        SUM(f.sales) AS revenue_total,
        COUNT(DISTINCT f.fact_id) AS total_transacciones,
        ROUND(AVG(f.sales), 2) AS ticket_promedio
    FROM fact_ventas f
    JOIN dim_tiempo t ON f.date_key = t.date_key
    GROUP BY t.anio, t.mes, t.trimestre
    ORDER BY t.anio, t.mes
"""

df_evolucion = pd.read_sql(query_evolucion_ventas, conn)
df_evolucion["periodo"] = df_evolucion["anio"].astype(str) + "-" + df_evolucion["mes"].astype(str).str.zfill(2)

print("EVOLUCIÓN MENSUAL DE VENTAS:")
print(df_evolucion[["periodo", "revenue_total", "total_transacciones", "ticket_promedio"]].to_string(index=False))

# Análisis de tendencia
revenue_total = df_evolucion["revenue_total"].sum()
mes_max = df_evolucion.loc[df_evolucion['revenue_total'].idxmax(), 'periodo']
mes_min = df_evolucion.loc[df_evolucion['revenue_total'].idxmin(), 'periodo']

print(f"\n• Revenue total período: ${revenue_total:,.2f}")
print(f"• Mes con mayor ventas: {mes_max}")
print(f"• Mes con menor ventas: {mes_min}")

# 2. ¿Qué países o regiones generan más ingresos?
print("\n\n2. PAÍSES/REGIONES CON MAYOR REVENUE")
print("-" * 50)

query_revenue_pais = """
    SELECT
        u.country,
        u.territory,
        SUM(f.sales) AS revenue_total,
        COUNT(DISTINCT f.fact_id) AS total_transacciones,
        ROUND(AVG(f.sales), 2) AS ticket_promedio
    FROM fact_ventas f
    JOIN dim_ubicacion u ON f.location_key = u.location_key
    JOIN dim_cliente c ON f.customer_key = c.customer_key
    GROUP BY u.country, u.territory
    ORDER BY revenue_total DESC
    LIMIT 10
"""

df_paises = pd.read_sql(query_revenue_pais, conn)
print("TOP 10 PAÍSES POR REVENUE:")
print(df_paises.to_string(index=False))

# 3. ¿Qué productos tienen mejor desempeño?
print("\n\n3. PRODUCTOS CON MEJOR DESEMPEÑO")
print("-" * 50)

query_top_productos = """
    SELECT
        p.product_code,
        p.product_line,
        SUM(f.sales) AS revenue_total,
        SUM(f.quantity_ordered) AS unidades_vendidas,
        COUNT(DISTINCT f.fact_id) AS total_transacciones,
        ROUND(AVG(f.sales), 2) AS ticket_promedio
    FROM fact_ventas f
    JOIN dim_producto p ON f.product_key = p.product_key
    GROUP BY p.product_code, p.product_line
    ORDER BY revenue_total DESC
    LIMIT 10
"""

df_productos = pd.read_sql(query_top_productos, conn)
print("TOP 10 PRODUCTOS POR REVENUE:")
print(df_productos.to_string(index=False))

# =============================================================================
# 5.2 NIVEL DIAGNÓSTICO
# =============================================================================

print("\n" + "=" * 80)
print("5.2 NIVEL DIAGNÓSTICO")
print("=" * 80)

# 4. ¿Qué regiones presentan bajo rendimiento?
print("\n4. REGIONES CON BAJO RENDIMIENTO")
print("-" * 50)

query_bajo_rendimiento = """
    SELECT
        u.territory,
        u.country,
        SUM(f.sales) AS revenue_total,
        COUNT(DISTINCT f.fact_id) AS total_transacciones,
        ROUND(AVG(f.sales), 2) AS ticket_promedio
    FROM fact_ventas f
    JOIN dim_ubicacion u ON f.location_key = u.location_key
    JOIN dim_cliente c ON f.customer_key = c.customer_key
    GROUP BY u.territory, u.country
    ORDER BY revenue_total ASC
    LIMIT 10
"""

df_bajo = pd.read_sql(query_bajo_rendimiento, conn)
print("REGIONES CON MENOR REVENUE:")
print(df_bajo.to_string(index=False))

# 5. ¿Qué productos tienen menor impacto en ventas?
print("\n\n5. PRODUCTOS CON MENOR IMPACTO EN VENTAS")
print("-" * 50)

query_menor_impacto = """
    SELECT
        p.product_code,
        p.product_line,
        SUM(f.sales) AS revenue_total,
        SUM(f.quantity_ordered) AS unidades_vendidas,
        COUNT(DISTINCT f.fact_id) AS total_transacciones
    FROM fact_ventas f
    JOIN dim_producto p ON f.product_key = p.product_key
    GROUP BY p.product_code, p.product_line
    ORDER BY revenue_total ASC
    LIMIT 10
"""

df_menor = pd.read_sql(query_menor_impacto, conn)
print("PRODUCTOS CON MENOR REVENUE:")
print(df_menor.to_string(index=False))

# =============================================================================
# 5.3 NIVEL ANALÍTICO
# =============================================================================

print("\n" + "=" * 80)
print("5.3 NIVEL ANALÍTICO")
print("=" * 80)

# 6. ¿Qué tipo de clientes generan mayor valor?
print("\n6. CLIENTES QUE GENERAN MAYOR VALOR")
print("-" * 50)

query_top_clientes = """
    SELECT
        c.customer_name,
        u.city,
        u.country,

        SUM(f.sales) AS revenue_total,

        COUNT(DISTINCT f.fact_id) AS total_transacciones,

        ROUND(AVG(f.sales),2) AS ticket_promedio,

        SUM(f.quantity_ordered) AS unidades_totales

    FROM fact_ventas f

    JOIN dim_cliente c
    ON f.customer_key = c.customer_key

    JOIN dim_ubicacion u
    ON f.location_key = u.location_key

    GROUP BY
        c.customer_name,
        u.city,
        u.country

    ORDER BY revenue_total DESC

    LIMIT 10;
"""

df_clientes = pd.read_sql(query_top_clientes, conn)
print("TOP 10 CLIENTES POR VALOR GENERADO:")
print(df_clientes.to_string(index=False))

# 7. ¿Existe alguna relación entre ubicación y comportamiento de compra?
print("\n\n7. RELACIÓN ENTRE UBICACIÓN Y COMPORTAMIENTO DE COMPRA")
print("-" * 50)

query_ubicacion_compras = """
    SELECT
        u.country,
        u.territory,
        COUNT(DISTINCT c.customer_name) AS num_clientes,
        COUNT(DISTINCT f.fact_id) AS total_transacciones,
        SUM(f.sales) AS revenue_total,
        ROUND(AVG(f.sales), 2) AS ticket_promedio,
        ROUND(AVG(f.quantity_ordered), 2) AS cantidad_promedio,
        COUNT(CASE WHEN c.deal_size = 'Large' THEN 1 END) AS ordenes_large,
        COUNT(CASE WHEN c.deal_size = 'Medium' THEN 1 END) AS ordenes_medium,
        COUNT(CASE WHEN c.deal_size = 'Small' THEN 1 END) AS ordenes_small
    FROM fact_ventas f
    JOIN dim_ubicacion u ON f.location_key = u.location_key
    JOIN dim_cliente c ON f.customer_key = c.customer_key
    GROUP BY u.country, u.territory
    ORDER BY revenue_total DESC
"""

df_ubicacion = pd.read_sql(query_ubicacion_compras, conn)
print("ANÁLISIS DE COMPORTAMIENTO POR UBICACIÓN:")
print(df_ubicacion.to_string(index=False))

# Análisis adicional: distribución de deal_size por territorio
query_dealsize_territory = """
    SELECT
        u.territory,
        c.deal_size,
        COUNT(*) AS cantidad_ordenes,
        SUM(f.sales) AS revenue_total
    FROM fact_ventas f
    JOIN dim_ubicacion u ON f.location_key = u.location_key
    JOIN dim_cliente c ON f.customer_key = c.customer_key
    GROUP BY u.territory, c.deal_size
    ORDER BY u.territory, c.deal_size
"""

df_deal_size = pd.read_sql(query_dealsize_territory, conn)
print("\n\nDISTRIBUCIÓN DE DEALSIZE POR TERRITORIO:")
print(df_deal_size.to_string(index=False))

# =============================================================================
# 5.4 NIVEL DE DECISIÓN
# =============================================================================

print("\n" + "=" * 80)
print("5.4 NIVEL DE DECISIÓN")
print("=" * 80)

print("\n8. RECOMENDACIONES PARA EL NEGOCIO")
print("-" * 50)

# Basado en los análisis anteriores, generar recomendaciones
top_pais = df_paises.iloc[0]['country']
top_region = df_paises.iloc[0]['territory']
top_producto = df_productos.iloc[0]['product_code']
bajo_pais = df_bajo.iloc[0]['country']
bajo_region = df_bajo.iloc[0]['territory']

print("RECOMENDACIONES ESTRATÉGICAS:")
print(f"""
1. FORTALECER PRESENCIA EN {top_pais.upper()} ({top_region}):
   - Este país genera el mayor revenue. Considerar expansión de inventario y marketing local.
   - Representa {df_paises.iloc[0]['revenue_total']/df_paises['revenue_total'].sum()*100:.1f}% del revenue total.

2. OPTIMIZAR PRODUCTO {top_producto.upper()}:
   - Es el producto más vendido. Asegurar stock suficiente y considerar promociones cruzadas.
   - Genera ${df_productos.iloc[0]['revenue_total']:,.2f} en revenue.

3. MEJORAR RENDIMIENTO EN {bajo_pais.upper()} ({bajo_region}):
   - Región con bajo rendimiento. Evaluar causas: competencia, preferencias locales, logística.
   - Solo genera ${df_bajo.iloc[0]['revenue_total']:,.2f} en revenue.

4. SEGMENTACIÓN DE CLIENTES:
   - Enfocarse en los top clientes identificados. Programas de fidelización y ofertas personalizadas.
   - Los 10 mejores clientes representan {df_clientes['revenue_total'].sum()/df_evolucion['revenue_total'].sum()*100:.1f}% del revenue total.

5. ESTRATEGIA POR TAMAÑO DE DEAL:
   - Analizar patrones de deal_size por región para ajustar precios y promociones.
   - Regiones con más 'Large' deals pueden soportar precios premium.

6. OPTIMIZACIÓN TEMPORAL:
   - Identificar patrones estacionales para planificar inventario y campañas de marketing.
   - Mes pico: {mes_max} - preparar capacidad adicional.

7. EXPANSIÓN GEOGRÁFICA:
   - Evaluar entrada a nuevos mercados basándose en el rendimiento de territories existentes.
   - Territories con crecimiento potencial: analizar datos de {df_ubicacion[df_ubicacion['num_clientes'] < df_ubicacion['num_clientes'].median()]['territory'].tolist()}.
""")

# Cerrar conexión
conn.close()
print("\n" + "=" * 80)
print("ANÁLISIS COMPLETADO - CONEXIÓN CERRADA")
print("=" * 80)
