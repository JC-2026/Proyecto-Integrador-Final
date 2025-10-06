"""
Proyecto Integrador Final BCP Data Analytics
Análisis de Hábitos de Consumo en Retail
---------------------------------------------------
Este script implementa un flujo de análisis ETL automatizado
(Extracción, Transformación y Carga) sobre datos transaccionales
minoristas. Permite identificar productos más vendidos,
clientes más activos y tendencias de venta mensual.

Autor: Juan Carlos Hernández Hernández
Fecha: 6 de octubre de 2025
"""

# ---------------------------------------------------
# 1. Importación de librerías necesarias
# ---------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------
# 2. Carga y exploración inicial de los datos
# ---------------------------------------------------
# Se carga el archivo CSV con las transacciones.
# Se asume que el archivo 'retail_transactions_30k.csv' está
# ubicado en el mismo directorio que este script.

print("Cargando datos...")
df = pd.read_csv('retail_transactions_30k.csv')

# Conversión de la columna de fecha a tipo datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

# Muestra de dimensiones iniciales
print(f"Dimensiones iniciales del dataset: {df.shape}")

# ---------------------------------------------------
# 3. Limpieza y transformación de los datos
# ---------------------------------------------------
# Eliminación de duplicados y registros nulos
df = df.drop_duplicates()
df = df.dropna(subset=['CustomerID', 'Description'])

# Filtrado de precios y cantidades no válidas
df = df[(df['UnitPrice'] > 0) & (df['Quantity'] > 0)]

# Creación de columna derivada: Total de venta por línea
df['TotalPrice'] = df['UnitPrice'] * df['Quantity']

# Muestra de dimensiones finales
print(f"Dimensiones después de la limpieza: {df.shape}")

# ---------------------------------------------------
# 4. Cálculo de métricas analíticas
# ---------------------------------------------------
# Producto más vendido por cantidad total
producto_top = df.groupby('Description')['Quantity'].sum().idxmax()

# Cliente más activo (mayor número de compras)
cliente_top = df['CustomerID'].value_counts().idxmax()

# Serie temporal: ventas totales por mes
ventas_mensuales = df.resample('M', on='InvoiceDate')['TotalPrice'].sum()

print("\nIndicadores clave calculados:")
print(f"Producto más vendido: {producto_top}")
print(f"Cliente más activo: {cliente_top}")
print(f"Total de ventas: {df['TotalPrice'].sum():,.2f}")

# ---------------------------------------------------
# 5. Visualización de resultados
# ---------------------------------------------------
# Genera un gráfico de ventas mensuales
plt.figure(figsize=(10, 5))
ventas_mensuales.plot(kind='line', title='Ventas mensuales')
plt.xlabel('Mes')
plt.ylabel('Total de ventas')
plt.grid(True)
plt.tight_layout()
plt.savefig('ventas_por_mes.png')
plt.close()

print("Gráfico 'ventas_por_mes.png' generado correctamente.")

# ---------------------------------------------------
# 6. Exportación de resultados
# ---------------------------------------------------
# Crea un resumen de métricas clave y lo exporta a CSV
resumen = {
    'producto_mas_vendido': producto_top,
    'cliente_mas_activo': cliente_top,
    'ventas_totales': round(df['TotalPrice'].sum(), 2)
}

pd.DataFrame([resumen]).to_csv('resumen_metricas.csv', index=False)
print("Archivo 'resumen_metricas.csv' guardado correctamente.")

# ---------------------------------------------------
# 7. Conclusión del proceso
# ---------------------------------------------------
print("\nProceso ETL y análisis completado con éxito.")
print("Resultados exportados a: 'ventas_por_mes.png' y 'resumen_metricas.csv'")
