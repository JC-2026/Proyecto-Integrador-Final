# Proyecto Integrador Final – BCP Data Analytics
## Análisis de Hábitos de Consumo en Retail

**Autor:** Juan Carlos Hernández Hernández
**Fecha:** 6 de octubre de 2025  

---

## 🧩 Descripción General

El presente proyecto constituye la entrega final del programa **BCP Data Analytics (DANL)**.  
Su propósito es desarrollar un flujo analítico automatizado que permita explorar, limpiar y analizar datos transaccionales de un negocio retail.

A partir del dataset `retail_transactions_30k.csv`, se implementa un proceso **ETL (Extracción, Transformación y Carga)** en Python que genera métricas clave sobre comportamiento de compra, productos más vendidos y evolución temporal de las ventas.

El proyecto se apoya en principios de analítica descriptiva y reproducibilidad computacional, siguiendo las mejores prácticas de documentación técnica y trazabilidad de resultados.

---

## 📂 Estructura del Repositorio

```
📦 Proyecto_Integrador_Retail
 ┣ 📄 analisis_retail_TM7F.py       # Script principal con flujo ETL y análisis
 ┣ 📄 retail_transactions_30k.csv        # Base de datos transaccional (30k registros)
 ┣ 📄 reporte_negocio_TM7F.md        # Reporte académico de resultados
 ┣ 📄 resumen_metricas.csv               # Métricas clave exportadas
 ┣ 📄 ventas_por_mes.png                 # Gráfico de tendencia mensual
 ┣ 📄 requirements.txt                   # Dependencias del entorno Python
 ┗ 📄 README.md                          # Documentación general del proyecto
```

---

## ⚙️ Requisitos Técnicos

El proyecto se desarrolló en entorno **Python 3.11** con las siguientes librerías:

```bash
pandas
numpy
matplotlib
```

Para instalar dependencias:
```bash
pip install -r requirements.txt
```

---

## 🚀 Ejecución del Proyecto

1. Clonar o descargar el repositorio del proyecto.  
2. Asegurar que el archivo `retail_transactions_30k.csv` se encuentre en el mismo directorio.  
3. Ejecutar el script principal:

```bash
python analisis_retail_comentado.py
```

4. Al finalizar, se generarán los siguientes resultados:
   - `resumen_metricas.csv` → archivo con métricas principales.  
   - `ventas_por_mes.png` → gráfico de evolución mensual de ventas.

---

## 📊 Resultados Esperados

Los análisis permiten obtener indicadores relevantes del comportamiento de compra, entre ellos:

| Indicador | Descripción |
|------------|-------------|
| **Producto más vendido** | Descripción del artículo con mayor cantidad acumulada de ventas. |
| **Cliente más activo** | Identificación del cliente con más compras registradas. |
| **Ventas mensuales** | Evolución temporal de las ventas totales, expresada en gráfico. |

El flujo automatizado puede extenderse fácilmente para incorporar métricas adicionales como margen de ganancia, frecuencia de compra o segmentación de clientes.

---

## 🧠 Análisis y Documentación

El proceso metodológico, la justificación teórica del modelo y la interpretación de resultados se detallan en el documento:

📄 **[`reporte_negocio_completo.md`](./reporte_negocio_completo.md)**

Allí se describen las fases del proceso ETL, las decisiones de limpieza de datos y las implicaciones analíticas de los hallazgos.

---

## 📚 Referencias

1. O’Neil, C. & Schutt, R. (2014). *Doing Data Science.* O’Reilly Media.  
2. Davenport, T. (2018). *Analytics at Work.* Harvard Business Review Press.  
3. Gartner (2024). *Data Analytics Frameworks and Practices.*  
4. Python Software Foundation (2024). *pandas documentation.*  

---

## 🧾 Licencia y Uso Académico

Este material se distribuye con fines **educativos y académicos**, como parte del programa *BCP Data Analytics (DANL)*.  
NO se autoriza su reproducción parcial o total.

---
