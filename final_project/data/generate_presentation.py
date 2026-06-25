from fpdf import FPDF
import os

class Presentation(FPDF):
    def __init__(self):
        super().__init__(orientation='L', unit='mm', format='A4')
        self.set_auto_page_break(auto=False)
        self.set_margins(8, 8, 8)
        self.PW = 297
        self.PH = 210

    def add_bg(self, r, g, b):
        self.set_fill_color(r, g, b)
        self.rect(0, 0, self.PW, self.PH, 'F')

    def accent_bar(self, y=0):
        self.set_fill_color(41, 128, 185)
        self.rect(0, y, self.PW, 4, 'F')

    def footer_bar(self):
        self.set_fill_color(44, 62, 80)
        self.rect(0, 200, self.PW, 10, 'F')
        self.set_text_color(180, 200, 220)
        self.set_font('Helvetica', 'I', 7)
        self.set_xy(8, 202)
        self.cell(0, 6, 'HR Attrition Analytics   |   Final Project   |   Camilo Lopez   |   2026', align='C')

    def title_slide(self):
        self.add_page()
        self.add_bg(44, 62, 80)
        self.set_text_color(52, 152, 219)
        self.set_font('Helvetica', 'B', 42)
        self.set_xy(10, 55)
        self.cell(self.PW - 20, 20, 'HR Attrition Analytics', align='C')
        self.set_text_color(236, 240, 241)
        self.set_font('Helvetica', '', 18)
        self.set_xy(10, 82)
        self.cell(self.PW - 20, 12, 'Analisis de Rotacion de Personal', align='C')
        self.set_font('Helvetica', '', 14)
        self.set_text_color(149, 165, 166)
        self.set_xy(10, 102)
        self.cell(self.PW - 20, 10, 'Power BI  |  Python  |  Spark  |  MLflow', align='C')
        self.accent_bar(130)
        self.set_text_color(189, 195, 199)
        self.set_font('Helvetica', '', 11)
        self.set_xy(10, 142)
        self.cell(self.PW - 20, 8, 'Camilo Lopez  |  Junio 2026', align='C')
        self.footer_bar()

    def section_title(self, num, title):
        self.set_fill_color(44, 62, 80)
        self.rect(0, 0, self.PW, 24, 'F')
        self.set_text_color(52, 152, 219)
        self.set_font('Helvetica', 'B', 11)
        self.set_xy(10, 6)
        self.cell(10, 14, f'0{num}', align='C')
        self.set_text_color(236, 240, 241)
        self.set_font('Helvetica', 'B', 20)
        self.set_xy(24, 5)
        self.cell(self.PW - 34, 16, title)
        self.accent_bar(24)

    def body_slide(self, num, title, items, col1=(236,240,241)):
        self.add_page()
        self.add_bg(30, 39, 52)
        self.section_title(num, title)
        y = 36
        for item in items:
            icon, text, sub = item[0], item[1], item[2] if len(item)>2 else None
            self.set_text_color(52, 152, 219)
            self.set_font('Helvetica', 'B', 13)
            self.set_xy(12, y)
            self.cell(8, 8, icon)
            self.set_text_color(236, 240, 241)
            self.set_x(24)
            self.cell(0, 8, text)
            y += 11
            if sub:
                for s in sub:
                    self.set_text_color(149, 165, 166)
                    self.set_font('Helvetica', '', 9)
                    self.set_xy(32, y)
                    self.cell(5, 5, '-')
                    self.set_x(38)
                    self.multi_cell(self.PW - 50, 5, s)
                    y += 6
            y += 2
        self.footer_bar()

    def kpi_slide(self, num, title, kpis, items, col1=(236,240,241)):
        self.add_page()
        self.add_bg(30, 39, 52)
        self.section_title(num, title)
        x = 12
        kw = 62
        gap = 9
        for kpi in kpis:
            self.set_fill_color(41, 128, 185)
            self.rect(x, 34, kw, 26, 'F')
            self.set_text_color(236, 240, 241)
            self.set_font('Helvetica', 'B', 17)
            self.set_xy(x, 36)
            self.cell(kw, 12, kpi[0], align='C')
            self.set_font('Helvetica', '', 8)
            self.set_xy(x, 48)
            self.cell(kw, 10, kpi[1], align='C')
            x += kw + gap
        y = 70
        for item in items:
            icon, text, sub = item[0], item[1], item[2] if len(item)>2 else None
            self.set_text_color(52, 152, 219)
            self.set_font('Helvetica', 'B', 13)
            self.set_xy(12, y)
            self.cell(8, 8, icon)
            self.set_text_color(236, 240, 241)
            self.set_x(24)
            self.cell(0, 8, text)
            y += 11
            if sub:
                for s in sub:
                    self.set_text_color(149, 165, 166)
                    self.set_font('Helvetica', '', 9)
                    self.set_xy(32, y)
                    self.cell(5, 5, '-')
                    self.set_x(38)
                    self.multi_cell(self.PW - 50, 5, s)
                    y += 6
            y += 2
        self.footer_bar()


pdf = Presentation()

# Slide 1: Title
pdf.title_slide()

# Slide 2: Contexto
pdf.body_slide(1, 'Contexto del Negocio', [
    ('!', 'Problema: La rotacion de personal impacta costos operativos, productividad y clima laboral.'),
    ('?', 'Objetivo: Identificar factores clave de attrition y construir un dashboard interactivo para RR.HH.'),
    ('@', 'Dataset: IBM HR Analytics - 1,470 empleados, 35 variables, ~16% tasa de attrition.'),
])

# Slide 3: Data
pdf.body_slide(2, 'Preparacion de Datos & EDA', [
    ('#', 'Limpieza (Python / clean_and_eda.py)', [
        'Eliminacion: EmployeeCount, StandardHours, Over18, tasas diarias/horarias/mensuales',
        'Codificacion: Attrition binaria, categoricas a tipo category',
        'Resultado: 28 columnas, 0 valores nulos, 1,470 registros',
    ]),
    ('$', 'Analisis Exploratorio', [
        'Distribucion de attrition, correlaciones, boxplots (ingreso, edad, antiguedad)',
        'Mayor attrition en empleados con overtime, baja satisfaccion, ingresos bajos',
    ]),
])

# Slide 4: Dashboard
pdf.kpi_slide(3, 'Dashboard Power BI - KPIs', [
    ('1,470', 'Total Employees'),
    ('237', 'Attrition Count'),
    ('16.1%', 'Attrition Rate'),
    ('$6,502', 'Avg Monthly Income'),
], [
    ('5', '5 paginas | Tema Fluent 2 | 1920x1080', [
        'Slicers interactivos: Departamento, Rol, Genero, Satisfaccion, Overtime',
    ]),
    ('A', 'Pagina 1 - KPIs Ejecutivos', [
        'Tarjetas con metricas clave, barras de attrition por depto y rol',
        'Linea de antiguedad por edad, attrition vs anos sin promocion',
    ]),
    ('B', 'Pagina 2 - Overtime Drill-Down', [
        'Conteo de attrition segmentado por horas extra',
    ]),
    ('C', 'Pagina 3 - Analisis Interactivo', [
        'Dona attrition, barras por departamento y rol con 5 filtros',
    ]),
])

# Slide 5: Deep Dive
pdf.kpi_slide(4, 'Dashboard - Deep Dive & Avanzado', [
    ('$2.1M', 'Income Lost'),
    ('4.2', 'Avg Satisfaction'),
    ('7.0', 'Avg Years at Co.'),
    ('2.4', 'Yrs Since Promo.'),
], [
    ('D', 'Pagina 4 - Ingreso y Satisfaccion', [
        'Comparacion por departamento: overtime, ingreso, antiguedad, satisfaccion, training',
        'Attrition se dispara en empleados con baja satisfaccion y alto overtime',
    ]),
    ('E', 'Pagina 5 - Analisis Avanzado', [
        'Scatter: anos en empresa vs ingreso mensual, coloreado por attrition',
        'Treemap: attrition por rol laboral',
        'Tabla dinamica: attrition cruzando departamento x rol',
    ]),
])

# Slide 6: ML
pdf.body_slide(5, 'Modelado Predictivo (Synapse Spark + MLflow)', [
    ('1', 'Random Forest - 50 arboles, criterio gini (baseline)', [
        'Accuracy target, modelo base de comparacion',
    ]),
    ('2', 'KNN - 5 vecinos, distancia euclidiana, pesos por distancia', [
        'Requerio StandardScaler para normalizar variables',
    ]),
    ('3', 'XGBoost - 200 estimadores, max_depth=6, lr=0.1', [
        'scale_pos_weight para balancear clases (desbalance 84/16)',
        'Ajuste de threshold a 0.3 para mejorar deteccion de attrition',
    ]),
    ('@', 'Feature Engineering: One-hot encoding -> 41 variables predictivas', [
        'MLflow autologging para tracking de experimentos',
    ]),
])

# Slide 7: Conclusiones
pdf.body_slide(6, 'Conclusiones y Recomendaciones', [
    ('1', 'Overtime: El predictor mas fuerte de rotacion - revisar politica de horas extra.'),
    ('2', 'Satisfaccion: Puntajes bajos (<2/4) correlacionan fuertemente con attrition.'),
    ('3', 'Ingreso + Antiguedad: Empleados con ingreso bajo y poca experiencia = mayor riesgo.'),
    ('4', 'Promociones: Anos sin promocion prolongados incrementan significativamente la rotacion.'),
    ('5', 'Roles criticos: Sales Representative y Laboratory Technician concentran mayor attrition.'),
])

# Slide 8: Cierre
pdf.add_page()
pdf.add_bg(44, 62, 80)
pdf.set_text_color(52, 152, 219)
pdf.set_font('Helvetica', 'B', 30)
pdf.set_xy(10, 65)
pdf.cell(pdf.PW - 20, 16, '"El analisis de attrition permite a RR.HH.', align='C')
pdf.set_xy(10, 84)
pdf.cell(pdf.PW - 20, 16, 'pasar de reactivo a predictivo."', align='C')
pdf.accent_bar(115)
pdf.set_text_color(189, 195, 199)
pdf.set_font('Helvetica', '', 12)
pdf.set_xy(10, 128)
pdf.cell(pdf.PW - 20, 8, 'Reduciendo costos y mejorando la retencion del talento clave.', align='C')
pdf.set_text_color(149, 165, 166)
pdf.set_font('Helvetica', '', 10)
pdf.set_xy(10, 150)
pdf.cell(pdf.PW - 20, 8, 'Herramientas: Power BI  |  Python  |  Spark  |  MLflow', align='C')
pdf.set_xy(10, 162)
pdf.cell(pdf.PW - 20, 8, 'Camilo Lopez  |  Junio 2026', align='C')
pdf.footer_bar()

output_path = os.path.join(os.path.dirname(__file__), 'Presentacion_HR_Attrition.pdf')
pdf.output(output_path)
print(f"PDF generado: {output_path}")
