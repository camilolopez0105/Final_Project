import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ── 1. Cargar datos ──────────────────────────────────────────────
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "hr_attrition.csv.csv"))

print("=" * 60)
print("DIMENSIONES ORIGINALES:", df.shape)
print("=" * 60)

# ── 2. Eliminar columnas irrelevantes ────────────────────────────
cols_drop = [
    "EmployeeCount",
    "EmployeeNumber",
    "Over18",
    "StandardHours",
    "DailyRate",
    "HourlyRate",
    "MonthlyRate",
]
df.drop(columns=cols_drop, inplace=True)
print(f"\nColumnas eliminadas ({len(cols_drop)}): {cols_drop}")
print("Dimensiones después de eliminar:", df.shape)

# ── 3. Convertir tipos ───────────────────────────────────────────

# Attrition → binario
df["Attrition"] = df["Attrition"].map({"Yes": 1, "No": 0})

# Strings → category
str_cols = ["BusinessTravel", "Department", "EducationField",
            "Gender", "JobRole", "MaritalStatus", "OverTime"]
for col in str_cols:
    df[col] = df[col].astype("category")

# Ordinales → category
ord_cols = ["Education", "EnvironmentSatisfaction", "JobInvolvement",
            "JobLevel", "JobSatisfaction", "PerformanceRating",
            "RelationshipSatisfaction", "StockOptionLevel", "WorkLifeBalance"]
for col in ord_cols:
    df[col] = df[col].astype("category")

print("\nTipos convertidos correctamente.")

# ── 4. Verificar nulos ───────────────────────────────────────────
nulls = df.isnull().sum()
print("\nValores nulos por columna:")
print(nulls[nulls > 0] if nulls.sum() > 0 else "No hay valores nulos.")

# ── 5. Resumen general ───────────────────────────────────────────
print("\n" + "=" * 60)
print("RESUMEN DEL DATASET LIMPIO")
print("=" * 60)
print(df.info())
print("\nEstadísticas numéricas:")
print(df.describe())
print("\nDistribución de Attrition:")
print(df["Attrition"].value_counts(normalize=True).round(4))

# ── 6. Visualizaciones EDA ───────────────────────────────────────
output_dir = os.path.join(os.path.dirname(__file__), "plots")
os.makedirs(output_dir, exist_ok=True)

sns.set_style("whitegrid")
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("EDA - Attrition Analysis", fontsize=16, fontweight="bold")

# 6a. Distribución de Attrition
attr_counts = df["Attrition"].value_counts()
axes[0, 0].pie(attr_counts, labels=["No", "Yes"], autopct="%1.1f%%",
               colors=["#2ecc71", "#e74c3c"], startangle=90)
axes[0, 0].set_title("Distribución de Attrition")

# 6b. Attrition por OverTime
ct = pd.crosstab(df["OverTime"], df["Attrition"], normalize="index")
ct.plot(kind="bar", ax=axes[0, 1], color=["#2ecc71", "#e74c3c"])
axes[0, 1].set_title("Attrition por OverTime")
axes[0, 1].set_ylabel("Proporción")
axes[0, 1].legend(["No", "Yes"])
axes[0, 1].tick_params(axis="x", rotation=0)

# 6c. Attrition por Department
ct2 = pd.crosstab(df["Department"], df["Attrition"], normalize="index")
ct2.plot(kind="bar", ax=axes[0, 2], color=["#2ecc71", "#e74c3c"])
axes[0, 2].set_title("Attrition por Department")
axes[0, 2].set_ylabel("Proporción")
axes[0, 2].legend(["No", "Yes"])
axes[0, 2].tick_params(axis="x", rotation=45)

# 6d. MonthlyIncome vs Attrition (boxplot)
sns.boxplot(x="Attrition", y="MonthlyIncome", data=df, ax=axes[1, 0],
            palette=["#2ecc71", "#e74c3c"])
axes[1, 0].set_title("MonthlyIncome vs Attrition")
axes[1, 0].set_xticklabels(["No", "Yes"])

# 6e. Age vs Attrition (histograma)
sns.histplot(data=df, x="Age", hue="Attrition", kde=True, ax=axes[1, 1],
             palette=["#2ecc71", "#e74c3c"], element="step")
axes[1, 1].set_title("Distribución de Age por Attrition")

# 6f. YearsAtCompany vs Attrition
sns.boxplot(x="Attrition", y="YearsAtCompany", data=df, ax=axes[1, 2],
            palette=["#2ecc71", "#e74c3c"])
axes[1, 2].set_title("YearsAtCompany vs Attrition")
axes[1, 2].set_xticklabels(["No", "Yes"])

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig(os.path.join(output_dir, "eda_overview.png"), dpi=150, bbox_inches="tight")
print(f"\nGráfico guardado: {output_dir}/eda_overview.png")
plt.close()

# ── 7. Correlaciones numéricas ────────────────────────────────────
num_cols = df.select_dtypes(include="number").columns
corr = df[num_cols].corr()

plt.figure(figsize=(14, 10))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdYlGn_r", center=0,
            square=True, linewidths=0.5)
plt.title("Matriz de Correlaciones (numéricas)", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "correlaciones.png"), dpi=150, bbox_inches="tight")
print(f"Gráfico guardado: {output_dir}/correlaciones.png")
plt.close()

# ── 8. Correlaciones con Attrition ────────────────────────────────
attr_corr = corr["Attrition"].drop("Attrition").sort_values()
print("\nCorrelaciones con Attrition:")
print(attr_corr.round(4))

plt.figure(figsize=(8, 6))
colors = ["#e74c3c" if v < 0 else "#2ecc71" for v in attr_corr]
attr_corr.plot(kind="barh", color=colors)
plt.title("Correlación con Attrition", fontsize=14, fontweight="bold")
plt.xlabel("Correlación")
plt.axvline(x=0, color="black", linewidth=0.8)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "corr_attrition.png"), dpi=150, bbox_inches="tight")
print(f"Gráfico guardado: {output_dir}/corr_attrition.png")
plt.close()

# ── 9. Guardar dataset limpio ────────────────────────────────────
clean_path = os.path.join(os.path.dirname(__file__), "hr_attrition_clean.csv")
df.to_csv(clean_path, index=False)
print(f"\nDataset limpio guardado: {clean_path}")
print("Forma final:", df.shape)
