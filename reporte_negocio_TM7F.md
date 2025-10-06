# Reporte Académico del Proyecto Integrador Final – BCP Data Analytics (DANL)
## Análisis de Hábitos de Consumo en Retail

**Autor:** Juan Carlos Hernández Hernández 
**Fecha:** 6 de octubre de 2025  

---

## 1. Planteamiento del Problema

### Pregunta de investigación
¿Qué factores influyen en la frecuencia y volumen de compra de los clientes del sector retail?

### Objetivo general
Analizar el comportamiento de compra y determinar los productos y clientes con mayor impacto económico dentro del conjunto de datos retail.

### Objetivos específicos
- Identificar los productos más vendidos y los clientes más activos.  
- Analizar la evolución temporal de las ventas para detectar tendencias.  
- Desarrollar un flujo de análisis automatizado y reproducible mediante Python.  

### Hipótesis
Los productos de alta rotación contribuyen de manera desproporcionada al total de ventas, evidenciando un patrón de concentración de ingresos según el principio de Pareto (80/20).

### Relevancia
El análisis de hábitos de compra permite comprender la dinámica del mercado y optimizar la gestión de inventario, la segmentación de clientes y las estrategias de fidelización. Desde un enfoque analítico, este estudio busca demostrar la utilidad de herramientas de ciencia de datos para la toma de decisiones en contextos empresariales.

---

## 2. Descripción y Calidad de los Datos

Los datos analizados provienen del archivo **`retail_transactions_30k.csv`**, el cual contiene 30,000 registros de transacciones minoristas simuladas con variables de producto, cantidad, precio y fecha.

### Origen y características
El conjunto de datos es **sintético y anonimizado**, diseñado con fines académicos para reproducir escenarios de ventas reales sin comprometer la privacidad de los clientes. Cada transacción incluye las variables `InvoiceNo`, `CustomerID`, `Description`, `Quantity`, `UnitPrice` y `InvoiceDate`.

### Validación y calidad
Se realizó una limpieza de datos eliminando duplicados, registros con valores nulos y transacciones con precios o cantidades no válidas. Asimismo, se generó una columna derivada denominada **`TotalPrice`**, que representa el monto total por línea de venta.

### Consideraciones éticas
Al ser un conjunto de datos sintético, no existen riesgos de exposición de información personal. Sin embargo, se adoptó una perspectiva ética en la manipulación de datos, priorizando la transparencia y la reproducibilidad del análisis.

---

## 3. Marco Teórico y Proceso ETL

El proceso **ETL (Extracción, Transformación y Carga)** constituye la base metodológica del análisis de datos. A través de esta secuencia, los datos crudos se convierten en información estructurada, lista para el análisis exploratorio.

1. **Extracción:** lectura del dataset mediante la librería `pandas` en Python.  
2. **Transformación:** limpieza, normalización y cálculo de nuevas variables (TotalPrice).  
3. **Carga:** almacenamiento de los resultados y métricas en archivos CSV y gráficos en formato PNG.

Este flujo automatizado se implementó en el archivo **`analisis_retail_comentado.py`**, que ejecuta el proceso de inicio a fin con trazabilidad y comentarios explicativos.

---

## 4. Resultados e Interpretación

A partir del procesamiento de datos, se obtuvieron los siguientes indicadores clave:

| Indicador | Descripción |
|------------|-------------|
| **Producto más vendido** | Artículo con la mayor cantidad acumulada de ventas. |
| **Cliente más activo** | Identificación del cliente con más transacciones registradas. |
| **Ventas mensuales** | Evolución de las ventas totales a lo largo del tiempo. |

### Interpretación
Los resultados revelan que un número reducido de productos concentra la mayor parte de las ventas, reflejando el principio de Pareto. Además, las ventas muestran una tendencia ascendente hacia los meses finales del año, lo que podría asociarse a periodos de alta demanda o estacionalidad. Estos hallazgos ofrecen una base sólida para la toma de decisiones estratégicas en entornos de negocio.

---

## 5. Visualización y Justificación

El proyecto incluye un gráfico de líneas (**`ventas_por_mes.png`**) que representa la evolución de las ventas mensuales.  

Se optó por este tipo de visualización porque permite:
- Analizar tendencias temporales con claridad.  
- Identificar picos o caídas en periodos específicos.  
- Facilitar la comunicación de resultados a audiencias no técnicas.

La visualización constituye un componente esencial de la analítica descriptiva, ya que transforma los datos numéricos en representaciones comprensibles que facilitan la interpretación y toma de decisiones.

---

## 6. Conclusiones y Limitaciones

### Conclusiones
El análisis permitió identificar patrones de consumo y variables determinantes en las ventas del retail. Se verificó la hipótesis inicial: un conjunto limitado de productos genera la mayor proporción de ingresos totales. Este comportamiento sugiere la conveniencia de concentrar esfuerzos comerciales en líneas de alto rendimiento.

El proceso ETL demostró la eficacia de herramientas como `pandas` y `matplotlib` para manipular, transformar y visualizar grandes volúmenes de datos de manera automatizada.

### Limitaciones
El estudio se basa en un dataset simulado que no contempla factores externos como promociones, campañas de marketing o variaciones estacionales reales. Asimismo, no se incluyeron modelos predictivos o de aprendizaje automático, por lo que los hallazgos se restringen a un análisis descriptivo.

---

## 7. Recomendaciones Prácticas

1. **Optimización del inventario:** concentrar el stock en los productos de mayor rotación y eliminar referencias con baja demanda.  
2. **Segmentación de clientes:** aplicar técnicas de clustering para identificar patrones de comportamiento de compra.  
3. **Monitoreo continuo:** automatizar el proceso ETL y generar dashboards periódicos en Power BI o Streamlit.  
4. **Ampliación del análisis:** incorporar variables externas (promociones, canales de venta, regiones) para enriquecer el modelo analítico.  

Estas recomendaciones buscan fortalecer el proceso de toma de decisiones basado en datos y mejorar la eficiencia operativa del negocio.

---

## 8. Referencias Bibliográficas

1. O’Neil, C. & Schutt, R. (2014). *Doing Data Science.* O’Reilly Media.  
2. Davenport, T. (2018). *Analytics at Work.* Harvard Business Review Press.  
3. Gartner (2024). *Data Analytics Frameworks and Practices.*  
4. Python Software Foundation (2024). *pandas documentation.*  

---
