import ast
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

sns.set_theme(style="whitegrid")


# ==============================================================================
# EJERCICIO 1: Ventas internacionales (online_retail_II.csv)
# ==============================================================================
def ejercicio_1():
    df = pd.read_csv("online_retail_II.csv")
    print(df.info())
    print("Nulos:\n", df.isnull().sum())

    # Limpieza
    df = df.dropna(subset=["Customer ID"]).copy()
    df = df[(df["Quantity"] > 0) & (df["Price"] > 0)].copy()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Total_Venta"] = df["Quantity"] * df["Price"]
    df["AnioMes"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    # Análisis
    ventas_pais = df.groupby("Country")["Total_Venta"].sum().sort_values(ascending=False)
    top10_prod = df.groupby("Description")["Total_Venta"].sum().sort_values(ascending=False).head(10)
    ventas_mes = df.groupby("AnioMes")["Total_Venta"].sum()

    print("\nTop 10 países:\n", ventas_pais.head(10))
    print("\nTop 10 productos:\n", top10_prod)

    # Matplotlib: barras y línea
    plt.figure(figsize=(10, 5))
    ventas_pais.head(10).plot(kind="bar", color="#14532D")
    plt.title("Top 10 Países por Ventas Totales")
    plt.ylabel("Total Venta")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(10, 5))
    plt.plot(ventas_mes.index, ventas_mes.values, marker="o", color="#1E40AF")
    plt.title("Evolución de Ventas Mensuales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Seaborn: gráfico con estilo y boxplot
    plt.figure(figsize=(10, 5))
    sns.barplot(x=top10_prod.values, y=top10_prod.index, palette="viridis")
    plt.title("Top 10 Productos Más Vendidos")
    plt.tight_layout()
    plt.show()

    p95 = df["Total_Venta"].quantile(0.95)
    top5_paises = ventas_pais.head(5).index
    sns.boxplot(
        data=df[(df["Country"].isin(top5_paises)) & (df["Total_Venta"] <= p95)],
        x="Country", y="Total_Venta", palette="Set2"
    )
    plt.title("Distribución de Total_Venta - Top 5 Países (<= P95)")
    plt.show()

    # Plotly: gráfico interactivo por país
    fig = px.bar(
        ventas_pais.head(15).reset_index(),
        x="Country", y="Total_Venta", color="Country",
        title="Ventas Internacionales por País (Interactivo)"
    )
    fig.show()


# ==============================================================================
# EJERCICIO 2: Enfermedad cardíaca (heart.csv)
# ==============================================================================
def ejercicio_2():
    df = pd.read_csv("heart.csv").drop(columns=["Unnamed: 0"], errors="ignore")
    print("Nulos:\n", df.isnull().sum())

    # Limpieza de nulos y rangos clínicos lógicos
    df_clean = df.dropna().copy()
    df_clean = df_clean[
        (df_clean["Age"].between(18, 100)) &
        (df_clean["RestBP"].between(80, 220)) &
        (df_clean["Chol"].between(100, 500))
    ].copy()
    df_clean["AHD_num"] = (df_clean["AHD"] == "Yes").astype(int)

    # Análisis
    print("\nPromedio edad por AHD:\n", df_clean.groupby("AHD")["Age"].mean().round(2))
    print("\nEstadísticas colesterol:\n", df_clean["Chol"].describe().round(2))
    print("\nPromedio presión arterial por AHD:\n", df_clean.groupby("AHD")["RestBP"].mean().round(2))

    # Matplotlib: histograma y dispersión
    plt.hist(df_clean["Chol"], bins=20, color="#14532D", edgecolor="white")
    plt.title("Distribución de Colesterol")
    plt.xlabel("Colesterol (mg/dl)")
    plt.ylabel("Frecuencia")
    plt.show()

    plt.scatter(df_clean["Age"], df_clean["RestBP"], c=df_clean["AHD_num"], cmap="coolwarm", alpha=0.75)
    plt.title("Edad vs Presión Arterial en Reposo")
    plt.xlabel("Edad")
    plt.ylabel("Presión Arterial (mm Hg)")
    plt.show()

    # Seaborn: heatmap de correlación y boxplot
    cols_num = ["Age", "RestBP", "Chol", "MaxHR", "Oldpeak", "AHD_num"]
    sns.heatmap(df_clean[cols_num].corr(), annot=True, fmt=".2f", cmap="coolwarm")
    plt.title("Heatmap de Correlación Clínica")
    plt.show()

    sns.boxplot(data=df_clean, x="AHD", y="RestBP", palette="Set1")
    plt.title("Presión Arterial según Enfermedad Cardíaca")
    plt.show()

    # Plotly: scatter interactivo Edad vs Presión
    fig = px.scatter(
        df_clean, x="Age", y="RestBP", color="AHD",
        hover_data=["Chol", "MaxHR", "Oldpeak"],
        title="Edad vs Presión Arterial por Diagnóstico Cardíaco"
    )
    fig.show()


# ==============================================================================
# EJERCICIO 3: Evolución de homicidios en Colombia (homicidio.csv)
# ==============================================================================
def ejercicio_3():
    df = pd.read_csv("homicidio.csv", low_memory=False)
    df = df.dropna(subset=["FECHA HECHO", "DEPARTAMENTO", "CANTIDAD"]).copy()
    df["FECHA HECHO"] = pd.to_datetime(df["FECHA HECHO"], dayfirst=True, errors="coerce")
    df = df.dropna(subset=["FECHA HECHO"]).copy()
    df["ANIO"] = df["FECHA HECHO"].dt.year
    df["CANTIDAD"] = pd.to_numeric(df["CANTIDAD"], errors="coerce")

    # Últimos 5 años completos (2021-2025; 2026 solo tiene enero)
    df_5y = df[df["ANIO"].isin([2021, 2022, 2023, 2024, 2025])].copy()

    total_depto = df_5y.groupby("DEPARTAMENTO")["CANTIDAD"].sum().sort_values(ascending=False)
    tendencia_anual = df_5y.groupby("ANIO")["CANTIDAD"].sum()
    pivot_depto = df_5y.pivot_table(
        index="DEPARTAMENTO", columns="ANIO", values="CANTIDAD", aggfunc="sum", fill_value=0
    )

    crecimiento_abs = (pivot_depto[2025] - pivot_depto[2021]).sort_values(ascending=False)
    base_50 = pivot_depto[pivot_depto[2021] >= 50]
    crecimiento_pct = ((base_50[2025] - base_50[2021]) / base_50[2021] * 100).sort_values(ascending=False)

    print("Top 5 departamentos:\n", total_depto.head(5))
    print("\nTendencia anual nacional:\n", tendencia_anual)
    print("\nMayor crecimiento absoluto (2021->2025):\n", crecimiento_abs.head(5))
    print("\nMayor crecimiento % (base>=50):\n", crecimiento_pct.head(5).round(2))

    # Matplotlib: línea anual
    plt.plot(tendencia_anual.index, tendencia_anual.values, marker="o", color="#B91C1C", linewidth=2.5)
    plt.title("Tendencia Nacional de Homicidios en Colombia (2021-2025)")
    plt.xlabel("Año")
    plt.ylabel("Total de Víctimas")
    plt.grid(True)
    plt.show()

    # Seaborn: heatmap departamento vs año
    sns.heatmap(pivot_depto.loc[total_depto.head(10).index], annot=True, fmt=".0f", cmap="YlOrRd")
    plt.title("Heatmap Homicidios: Top 10 Departamentos vs Año")
    plt.show()

    # Plotly: tendencia interactiva
    df_top5 = df_5y[df_5y["DEPARTAMENTO"].isin(total_depto.head(5).index)]
    df_top5 = df_top5.groupby(["ANIO", "DEPARTAMENTO"])["CANTIDAD"].sum().reset_index()
    fig = px.line(
        df_top5, x="ANIO", y="CANTIDAD", color="DEPARTAMENTO", markers=True,
        title="Tendencia Interactiva de Homicidios - Top 5 Departamentos (2021-2025)"
    )
    fig.show()


# ==============================================================================
# EJERCICIO 4: Éxito comercial en películas (movies_metadata.csv)
# ==============================================================================
def ejercicio_4():
    df = pd.read_csv("movies_metadata.csv", low_memory=False)
    df["budget"] = pd.to_numeric(df["budget"], errors="coerce")
    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")
    df["vote_average"] = pd.to_numeric(df["vote_average"], errors="coerce")

    df_fin = df[(df["budget"] > 0) & (df["revenue"] > 0)].dropna(subset=["title", "budget", "revenue"]).copy()

    # Análisis
    top10 = df_fin.sort_values(by="revenue", ascending=False).head(10)[
        ["title", "budget", "revenue", "vote_average"]
    ]
    corr = df_fin["budget"].corr(df_fin["revenue"])

    def extraer_generos(valor):
        try:
            return [g["name"] for g in ast.literal_eval(valor) if isinstance(g, dict) and "name" in g]
        except Exception:
            return []

    df_fin["genero"] = df_fin["genres"].apply(extraer_generos)
    rating_genero = df_fin.explode("genero").groupby("genero")["vote_average"].mean().sort_values(ascending=False)

    print("Top 10 películas por ingresos:\n", top10)
    print(f"\nCorrelación Presupuesto vs Ingresos: {corr:.4f}")
    print("\nPromedio calificación por género:\n", rating_genero.round(2))

    # Matplotlib: dispersión
    plt.scatter(df_fin["budget"] / 1e6, df_fin["revenue"] / 1e6, alpha=0.4, color="#14532D")
    plt.title("Presupuesto vs Ingresos (Millones USD)")
    plt.xlabel("Presupuesto (M USD)")
    plt.ylabel("Ingresos (M USD)")
    plt.show()

    # Seaborn: regresión lineal
    sns.regplot(
        x=df_fin["budget"] / 1e6, y=df_fin["revenue"] / 1e6,
        scatter_kws={"alpha": 0.35}, line_kws={"color": "red"}
    )
    plt.title(f"Regresión Lineal Presupuesto vs Ingresos (r = {corr:.2f})")
    plt.xlabel("Presupuesto (M USD)")
    plt.ylabel("Ingresos (M USD)")
    plt.show()

    # Plotly: gráfico interactivo de ingresos
    fig = px.bar(
        top10, x="revenue", y="title", orientation="h", color="vote_average",
        hover_data=["budget"], title="Top 10 Películas con Mayores Ingresos (Interactivo)"
    )
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    fig.show()


if __name__ == "__main__":
    # Descomenta el ejercicio que quieras ejecutar:
    # ejercicio_1()
    # ejercicio_2()
    # ejercicio_3()
    # ejercicio_4()
    pass