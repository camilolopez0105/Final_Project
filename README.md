# HR Attrition Analytics

Análisis integral de rotación de personal (attrition) utilizando **Power BI**, **Python**, **Apache Spark (Synapse)** y **MLflow**. El proyecto limpia, explora, visualiza y modela datos del dataset _IBM HR Analytics_ para identificar los factores críticos que impulsan la deserción laboral y entregar recomendaciones accionables a RR.HH.

## Stack Tecnológico

| Herramienta       | Propósito                                    |
| ----------------- | -------------------------------------------- |
| **Power BI**      | Dashboard interactivo con 5 páginas y KPIs   |
| **Python**        | Limpieza, EDA y generación de presentación   |
| **Synapse Spark** | Modelado predictivo (RF, KNN, XGBoost)       |
| **MLflow**        | Tracking de experimentos y autologging       |

## Flujo del Proyecto

1. **Limpieza y EDA** — `clean_and_eda.py`: elimina columnas irrelevantes, codifica variables, analiza distribuciones y correlaciones.
2. **Dashboard Power BI** — `Final_Project.pbix`: 5 páginas con slicers interactivos, KPIs ejecutivos, drill-down por departamento/rol/overtime y análisis avanzado (scatter, treemap, tabla dinámica).
3. **Modelado Predictivo** — Notebooks en Spark: Random Forest (baseline), KNN y XGBoost con ajuste de threshold para clases desbalanceadas (84/16).
4. **Presentación** — `generate_presentation.py` genera un PDF profesional con hallazgos y conclusiones.

## Dashboard

| Página                         | Contenido clave                                      |
| ------------------------------ | ---------------------------------------------------- |
| KPIs Ejecutivos                | 1,470 empleados · 16.1% attrition · $6,502 ingreso  |
| Overtime Drill-Down            | Attrition segmentado por horas extras                |
| Análisis Interactivo           | Dona, barras, 5 filtros cruzados                    |
| Ingreso y Satisfacción         | Comparación por depto: overtime, ingreso, antigüedad |
| Análisis Avanzado              | Scatter, treemap por rol, tabla departamento × rol  |

## Vistas del Proyecto

![FP1](final_project/FP1.png)

![FP2](final_project/FP2.png)

![FP3](final_project/FP3.png)

## Hallazgos Principales

- **Overtime** es el predictor más fuerte de rotación.
- **Satisfacción baja** (< 2/4) correlaciona fuertemente con attrition.
- **Ingreso bajo + poca antigüedad** = mayor riesgo de deserción.
- **Sales Representative** y **Laboratory Technician** concentran la mayor attrition.
- **Años sin promoción** prolongados incrementan significativamente la rotación.

## Repositorio

```
final_project/
├── data/
│   ├── hr_attrition.csv.csv           # Dataset original
│   ├── hr_attrition_clean.csv         # Dataset limpio
│   ├── clean_and_eda.py               # Limpieza y análisis exploratorio
│   ├── generate_presentation.py       # Generación de PDF
│   ├── Notebook_dmf.ipynb             # Notebook de modelado
│   ├── Final_Project.pbix             # Dashboard Power BI
│   └── Presentacion_HR_Attrition.pdf  # Presentación final
├── FP1.png
├── FP2.png
├── FP3.png
└── .vscode/
```

## Autor

**Camilo Lopez** — Junio 2026  
Bootcamp de Data Analytics
