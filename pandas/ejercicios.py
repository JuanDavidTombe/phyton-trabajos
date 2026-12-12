import pandas as pd

# ==========================================
# EJERCICIO 1: Ventas por categoría (CSV)
# ==========================================
print("--- Ejercicio 1 ---")
df1 = pd.read_csv("ventas_categoria.csv")
resumen_cat = df1.groupby("categoria")["total"].agg(
    total_vendido="sum",
    promedio="mean",
    maximo="max",
    minimo="min"
).sort_values(by="total_vendido", ascending=False)
print(resumen_cat, "\n")


# ==========================================
# EJERCICIO 2: Ventas mensuales (Datetime)
# ==========================================
print("--- Ejercicio 2 ---")
df2 = pd.read_csv("ventas_fechas.csv")
df2["fecha"] = pd.to_datetime(df2["fecha"])
df2["anio"] = df2["fecha"].dt.year
df2["mes"] = df2["fecha"].dt.month
ventas_mensuales = df2.groupby(["anio", "mes"])["total"].sum().reset_index()
print(ventas_mensuales, "\n")


# ==========================================
# EJERCICIO 3: Ventas por zona (Excel)
# ==========================================
print("--- Ejercicio 3 ---")
df3 = pd.read_excel("ventas_vendedores.xlsx")
resumen_zona = df3.groupby("zona")["total"].agg(
    total_vendido="sum",
    promedio="mean",
    conteo_ventas="count"
)
print(resumen_zona, "\n")


# ==========================================
# EJERCICIO 4: Múltiples agregaciones (.agg)
# ==========================================
# Requiere: ventas_detalladas.csv
def ejercicio_4():
    df4 = pd.read_csv("ventas_detalladas.csv")
    resumen = df4.groupby("categoria").agg({
        "total": "sum",
        "precio": "mean",
        "cantidad": "sum"
    })
    print("--- Ejercicio 4 ---")
    print(resumen, "\n")


# ==========================================
# EJERCICIO 5: Merge clientes y compras
# ==========================================
print("--- Ejercicio 5 ---")
clientes = pd.read_csv("clientes.csv")
compras = pd.read_csv("compras.csv")
consolidado = pd.merge(clientes, compras, on="id_cliente", how="inner")
print(consolidado, "\n")


# ==========================================
# EJERCICIO 6: Merge con left_on y right_on
# ==========================================
print("--- Ejercicio 6 ---")
productos = pd.read_csv("productos.csv")
inventario = pd.read_csv("inventario.csv")
prod_inv = pd.merge(
    productos,
    inventario,
    left_on="id_producto",
    right_on="cod_producto",
    how="outer"
)
print(prod_inv)
print("Nulos por columna:\n", prod_inv.isnull().sum(), "\n")


# ==========================================
# EJERCICIO 7: Join por índice
# ==========================================
# Requiere: empleados.csv y salarios.csv
def ejercicio_7():
    empleados = pd.read_csv("empleados.csv").set_index("id_empleado")
    salarios = pd.read_csv("salarios.csv").set_index("id_empleado")
    df_unido = empleados.join(salarios, how="left")
    print("--- Ejercicio 7 ---")
    print(df_unido)
    print("Nulos:\n", df_unido.isnull().sum(), "\n")


# ==========================================
# EJERCICIO 8: Concat vertical (trimestre)
# ==========================================
# Requiere: ventas_enero.csv, ventas_febrero.csv, ventas_marzo.csv
def ejercicio_8():
    enero = pd.read_csv("ventas_enero.csv")
    febrero = pd.read_csv("ventas_febrero.csv")
    marzo = pd.read_csv("ventas_marzo.csv")
    ventas_trimestre = pd.concat([enero, febrero, marzo], axis=0, ignore_index=True)
    print("--- Ejercicio 8 ---")
    print(ventas_trimestre, "\n")


# ==========================================
# EJERCICIO 9: Concat horizontal (notas)
# ==========================================
# Requiere: notas_matematicas.csv y notas_estadistica.csv
def ejercicio_9():
    matematicas = pd.read_csv("notas_matematicas.csv")
    estadistica = pd.read_csv("notas_estadistica.csv")
    tabla_academica = pd.concat([matematicas, estadistica], axis=1)
    print("--- Ejercicio 9 ---")
    print(tabla_academica, "\n")


# ==========================================
# EJERCICIO 10: Integración CSV + Excel + JSON
# ==========================================
# Requiere: ventas.csv, clientes.xlsx, regiones.json
def ejercicio_10():
    ventas = pd.read_csv("ventas.csv")
    clientes_xl = pd.read_excel("clientes.xlsx")
    regiones = pd.read_json("regiones.json")
    tabla = pd.merge(ventas, clientes_xl, on="id_cliente", how="left")
    tabla = pd.merge(tabla, regiones, on="id_region", how="left")
    print("--- Ejercicio 10 ---")
    print(tabla.head(), "\n")


# ==========================================
# EJERCICIO 11: Proyecto integrador completo
# ==========================================
# Requiere: ventas_2025.csv, clientes.xlsx, productos.csv, regiones.json
def ejercicio_11():
    ventas = pd.read_csv("ventas_2025.csv").drop_duplicates()
    clientes_xl = pd.read_excel("clientes.xlsx").drop_duplicates(subset=["id_cliente"])
    productos_df = pd.read_csv("productos.csv").drop_duplicates(subset=["id_producto"])
    regiones = pd.read_json("regiones.json")

    if "fecha" in ventas.columns:
        ventas["fecha"] = pd.to_datetime(ventas["fecha"], errors="coerce")
    if "total" in ventas.columns:
        ventas["total"] = ventas["total"].fillna(ventas["total"].median())

    df = ventas.merge(clientes_xl, on="id_cliente", how="left")
    df = df.merge(productos_df, on="id_producto", how="left", suffixes=("_cliente", "_producto"))
    df = df.merge(regiones, on="id_region", how="left")

    col_prod = "nombre_producto" if "nombre_producto" in df.columns else "producto"
    col_cli = "nombre_cliente" if "nombre_cliente" in df.columns else "id_cliente"

    print("--- Ejercicio 11 ---")
    print("Ventas por región:\n", df.groupby("region")["total"].sum().sort_values(ascending=False))
    print("\nVentas por producto:\n", df.groupby(col_prod)["total"].sum().sort_values(ascending=False))
    print("\nTicket promedio por cliente:\n", df.groupby(col_cli)["total"].mean().round(2))