import pandas as pd
import numpy as np
import unicodedata

# ==========================================
# EJERCICIO 1: Identificar y contar nulos
# ==========================================
print("--- Ejercicio 1 ---")
df1 = pd.DataFrame({
    "nombre": ["Ana", None, "María", "Pedro"],
    "edad": [20, 22, None, 21],
    "nota": [4.5, 3.8, None, 4.2]
})
nulos_col = df1.isnull().sum()
print(nulos_col)
print(f"Total de valores faltantes: {nulos_col.sum()}\n")


# ==========================================
# EJERCICIO 2: Identificar y eliminar duplicados
# ==========================================
print("--- Ejercicio 2 ---")
df2 = pd.DataFrame({
    "id": [1, 2, 3, 3, 4, 5, 5],
    "nombre": ["Ana", "Luis", "María", "María", "Pedro", "Juan", "Juan"],
    "edad": [20, 22, 19, 19, 21, 23, 23]
})
print(f"Duplicados encontrados: {df2.duplicated().sum()}")
df2 = df2.drop_duplicates().reset_index(drop=True)
print(df2)
print(f"Duplicados restantes: {df2.duplicated().sum()}\n")


# ==========================================
# EJERCICIO 3: Rellenar con mediana y promedio
# ==========================================
print("--- Ejercicio 3 ---")
df3 = pd.DataFrame({
    "nombre": ["Ana", "Luis", "María", "Pedro", "Juan"],
    "edad": [20, None, 19, 21, None],
    "nota": [4.5, 3.8, None, 4.2, 2.5]
})
df3["edad"] = df3["edad"].fillna(df3["edad"].median())
df3["nota"] = df3["nota"].fillna(df3["nota"].mean())
print(df3, "\n")


# ==========================================
# EJERCICIO 4: Detectar edades > 100 y corregir
# ==========================================
print("--- Ejercicio 4 ---")
df4 = pd.DataFrame({
    "nombre": ["Ana", "Luis", "María", "Pedro", "Juan"],
    "edad": [20, 22, 150, 19, 200]
})
mediana_valida = df4.loc[df4["edad"] <= 100, "edad"].median()
df4.loc[df4["edad"] > 100, "edad"] = mediana_valida
print(df4, "\n")


# ==========================================
# EJERCICIO 5: Limpiar espacios y formato Título
# ==========================================
print("--- Ejercicio 5 ---")
df5 = pd.DataFrame({
    "ciudad": ["cali ", " POPAYAN", "medellin", "Cali", " popayan "]
})
df5["ciudad"] = df5["ciudad"].str.strip().str.title()
print(df5, "\n")


# ==========================================
# EJERCICIO 6: Convertir tipos de datos
# ==========================================
print("--- Ejercicio 6 ---")
df6 = pd.DataFrame({
    "edad": ["20", "22", "19", "21"],
    "nota": ["4.5", "3.8", "4.0", "4.2"]
})
df6["edad"] = df6["edad"].astype(int)
df6["nota"] = df6["nota"].astype(float)
print(df6.dtypes)
print(df6, "\n")


# ==========================================
# EJERCICIO 7: Columna condicional estado
# ==========================================
print("--- Ejercicio 7 ---")
df7 = pd.DataFrame({
    "nombre": ["Ana", "Luis", "María", "Pedro"],
    "nota": [4.5, 3.8, 4.0, 2.9]
})
df7["estado"] = np.where(df7["nota"] >= 4.0, "Aprobado", "Reprobado")
print(df7, "\n")


# ==========================================
# EJERCICIO 8: Limpieza completa I
# ==========================================
print("--- Ejercicio 8 ---")
df8 = pd.DataFrame({
    "id": [1, 2, 3, 3, 4, 5],
    "nombre": ["Ana", "Luis", None, "María", "Pedro", "Juan"],
    "edad": [20, None, 150, 19, 21, 200],
    "nota": [4.5, 3.8, None, 4.0, None, 2.5],
    "ciudad": ["cali ", "POPAYAN", None, "Cali ", " popayan", "Medellin"]
})
df8 = df8.drop_duplicates(subset=["id"], keep="last").reset_index(drop=True)
df8.loc[(df8["edad"] < 0) | (df8["edad"] > 100), "edad"] = np.nan
df8["edad"] = df8["edad"].fillna(df8["edad"].median()).astype(int)
df8["nombre"] = df8["nombre"].fillna("Desconocido").str.strip().str.title()
df8["nota"] = df8["nota"].fillna(df8["nota"].mean()).round(2)
df8["ciudad"] = df8["ciudad"].fillna("Desconocida").str.strip().str.title()
df8["estado"] = np.where(df8["nota"] >= 4.0, "Aprobado", "Reprobado")
print(df8, "\n")


# ==========================================
# EJERCICIO 9: Columna estado_academico
# ==========================================
print("--- Ejercicio 9 ---")
df9 = pd.DataFrame({
    "nombre": ["Ana", "Luis", "María", "Pedro", "Juan", "Laura"],
    "nota": [4.8, 3.9, 4.2, 2.7, 3.5, 4.0],
    "asistencia": [95, 60, 85, 70, 50, 90]
})
cond9 = [
    (df9["nota"] >= 4.5) & (df9["asistencia"] >= 90),
    (df9["nota"] >= 4.0) & (df9["asistencia"] >= 80),
    (df9["nota"] >= 3.0)
]
df9["estado_academico"] = np.select(cond9, ["Excelente", "Bueno", "Regular"], default="Bajo")
print(df9, "\n")


# ==========================================
# EJERCICIO 10: Limpieza de clientes
# ==========================================
print("--- Ejercicio 10 ---")
df10 = pd.DataFrame({
    "cliente": ["Ana", "Luis", None, "Pedro", "Pedro", "Juan"],
    "edad": [25, None, 30, 150, 45, -5],
    "compras": [200000, 150000, None, 300000, 300000, 100000],
    "ciudad": ["cali ", "POPAYAN", None, "Cali", " cali ", "medellin"]
})
df10["ciudad"] = df10["ciudad"].fillna("Desconocida").str.strip().str.title()
df10["cliente"] = df10["cliente"].fillna("Desconocido").str.strip().str.title()
df10 = df10.drop_duplicates(subset=["cliente"], keep="last").reset_index(drop=True)
df10.loc[(df10["edad"] < 0) | (df10["edad"] > 100), "edad"] = np.nan
df10["edad"] = df10["edad"].fillna(df10["edad"].median()).astype(int)
df10["compras"] = df10["compras"].fillna(df10["compras"].mean())
print(df10, "\n")


# ==========================================
# EJERCICIO 11: Segmentación por compras
# ==========================================
print("--- Ejercicio 11 ---")
df11 = pd.DataFrame({
    "cliente": ["A", "B", "C", "D", "E", "F"],
    "total_compras": [120000, 450000, 800000, 250000, 600000, 300000]
})
cond11 = [
    df11["total_compras"] >= 700000,
    df11["total_compras"] >= 400000,
    df11["total_compras"] >= 200000
]
df11["segmento"] = np.select(cond11, ["Premium", "Oro", "Plata"], default="Bronce")
print(df11, "\n")


# ==========================================
# EJERCICIO 12: Ventas, descuentos y valor final
# ==========================================
print("--- Ejercicio 12 ---")
df12 = pd.DataFrame({
    "producto": ["A", "B", "C", "D"],
    "precio": [25000, 40000, 15000, 30000],
    "cantidad": [5, 3, 10, 4]
})
df12["total_venta"] = df12["precio"] * df12["cantidad"]
df12["descuento"] = np.where(df12["total_venta"] >= 200000, 0.10, 0.05)
df12["valor_final"] = df12["total_venta"] * (1 - df12["descuento"])
print(df12, "\n")


# ==========================================
# EJERCICIO 13: Ratio de deuda y riesgo
# ==========================================
print("--- Ejercicio 13 ---")
df13 = pd.DataFrame({
    "cliente": ["Ana", "Luis", "María", "Pedro", "Juan"],
    "ingreso": [3000000, 1800000, 4500000, 1200000, 2500000],
    "deuda": [500000, 1500000, 1000000, 900000, 400000]
})
df13["ratio_deuda"] = (df13["deuda"] / df13["ingreso"]).round(2)
cond13 = [df13["ratio_deuda"] < 0.2, df13["ratio_deuda"] <= 0.5]
df13["riesgo"] = np.select(cond13, ["Bajo", "Medio"], default="Alto")
print(df13, "\n")


# ==========================================
# EJERCICIO 14: Limpieza completa II
# ==========================================
print("--- Ejercicio 14 ---")
df14 = pd.DataFrame({
    "id": [1, 2, 3, 3, 4, 5, 6],
    "nombre": ["Ana", "Luis", None, "María", "Pedro", "Juan", "Laura"],
    "edad": [20, 22, None, 19, 150, -3, 21],
    "nota": [4.5, 3.8, None, 4.0, None, 2.5, 4.7],
    "ciudad": ["cali ", "POPAYAN", None, "Cali ", " popayan", "medellin", "CALI"]
})
df14 = df14.drop_duplicates(subset=["id"], keep="last").reset_index(drop=True)
df14.loc[(df14["edad"] < 0) | (df14["edad"] > 100), "edad"] = np.nan
df14["edad"] = df14["edad"].fillna(df14["edad"].median()).astype(int)
df14["nombre"] = df14["nombre"].fillna("Desconocido").str.strip().str.title()
df14["nota"] = df14["nota"].fillna(df14["nota"].mean()).round(2)
df14["ciudad"] = df14["ciudad"].fillna("Desconocida").str.strip().str.title()
df14["estado"] = np.where(df14["nota"] >= 4.0, "Aprobado", "Reprobado")
print(df14, "\n")


# ==========================================
# EJERCICIO 15: Promedio, rendimiento y resumen
# ==========================================
print("--- Ejercicio 15 ---")
df15 = pd.DataFrame({
    "estudiante": ["Ana", "Luis", "María", "Pedro", "Juan", "Laura", "Sofia"],
    "nota1": [4.5, 3.8, 4.0, 2.5, 3.0, 4.7, None],
    "nota2": [4.2, 3.5, None, 3.0, 2.8, 4.8, 4.0],
    "asistencia": [95, 70, 80, 60, 50, 98, 85]
})
prom_general = df15[["nota1", "nota2"]].stack().mean()
df15["nota1"] = df15["nota1"].fillna(prom_general).round(2)
df15["nota2"] = df15["nota2"].fillna(prom_general).round(2)
df15["promedio"] = ((df15["nota1"] + df15["nota2"]) / 2).round(2)
df15["estado"] = np.where(df15["promedio"] >= 3.0, "Aprobado", "Reprobado")
cond15 = [
    (df15["promedio"] >= 4.5) & (df15["asistencia"] >= 90),
    (df15["promedio"] >= 4.0) & (df15["asistencia"] >= 80),
    (df15["promedio"] >= 3.0)
]
df15["rendimiento"] = np.select(cond15, ["Excelente", "Bueno", "Regular"], default="Bajo")
print(df15)
print("\nResumen estadístico:")
print(df15.describe().round(2), "\n")


# ==========================================
# EJERCICIO 16: Exploración inicial (EDA)
# ==========================================
print("--- Ejercicio 16 ---")
df16 = pd.DataFrame({
    "Order_ID": [101, 102, 103, 104, 105, 106, 107],
    "Customer Name": ["Juan Pérez", "María López", None, "Carlos Ruiz", "Ana Gómez", "Luis Fernández", "María López"],
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Tablet", "Laptop", "mouse"],
    "Price": ["$1,200.50", "25.99", "45.00", "350", "550.75", "$1,200.50", "25.99"],
    "Quantity": [1, 2, 1, 1, 1, 1, 2],
    "Order Date": ["2023-01-15", "2023-01-15", "2023-01-16", "15/01/2023", "2023-01-17", "2023-01-15", "2023-01-15"],
    "City": ["Madrid", "Barcelona", "barcelona", "VALENCIA", "Sevilla", "Madrid", "Barcelona"]
})
print("Primeras 3 filas:\n", df16.head(3))
print("\nNulos por columna:\n", df16.isnull().sum())
print("\nDuplicados exactos:\n", df16[df16.duplicated(keep=False)])
print("\nValores únicos en columnas categóricas:")
for col in df16.select_dtypes(include="object").columns:
    print(f"  {col}: {df16[col].nunique()} únicos")
print("\nInformación general:")
df16.info()
print()


# ==========================================
# EJERCICIO 17: Imputación por departamento
# ==========================================
print("--- Ejercicio 17 ---")
df17 = pd.DataFrame({
    "Employee_ID": ["E001", "E002", "E003", "E004", "E005", "E002", "E006"],
    "Name": ["Ana García", "Luis Martínez", None, "Carlos López", "María Sánchez", "Luis Martínez", None],
    "Department": ["Sales", "IT", "IT", "HR", "Sales", "IT", "Finance"],
    "Salary": [45000, 52000, None, 38000, 47000, 52000, 42000],
    "Join_Date": ["2020-01-15", "2019-03-20", "2021-05-10", None, "2020-11-30", "2019-03-20", "2022-02-15"],
    "Performance_Score": [8.5, 9.0, 7.5, 8.0, 7.0, 9.0, None]
})
df17 = df17.drop_duplicates(keep="first").reset_index(drop=True)
df17["Salary"] = df17["Salary"].fillna(df17.groupby("Department")["Salary"].transform("median"))
df17["Name"] = df17["Name"].fillna("Empleado Desconocido")
df17["Join_Date"] = df17["Join_Date"].fillna(df17["Join_Date"].mode()[0])
df17["Performance_Score"] = df17["Performance_Score"].fillna(
    df17.groupby("Department")["Performance_Score"].transform("mean")
).fillna(df17["Performance_Score"].mean()).round(2)
print(df17, "\n")


# ==========================================
# EJERCICIO 18: Estandarización de productos
# ==========================================
print("--- Ejercicio 18 ---")
df18 = pd.DataFrame({
    "Product_ID": ["P001", "P002", "P003", "P004", "P005", "P006"],
    "Product_Name": ["laptop gaming", "MOUSE INALAMBRICO", "Teclado Mecánico", "monitor 4k", "AURICULARES GAMER", "silla ergonómica"],
    "Category": ["Electrónica", "Accesorio", "Electrónica", "electrónica", "accesorio", "Mobiliario"],
    "Price_USD": [1200.50, 45.99, 89.99, 350.00, 129.99, 299.99],
    "Weight_g": [2500, 150, 800, 5500, 350, 12500],
    "Stock": [15, 120, 45, 28, 67, 12],
    "Rating": ["4.5/5", "3.8/5", "4.2/5", "4.7/5", "4.0/5", "4.9/5"]
})

def quitar_acentos(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")

df18["Product_Name"] = df18["Product_Name"].str.strip().str.capitalize()
df18["Category"] = df18["Category"].str.strip().apply(quitar_acentos).str.capitalize()
df18["Price_EUR"] = (df18["Price_USD"] * 0.92).round(2)
df18["Weight_kg"] = (df18["Weight_g"] / 1000).round(3)
df18["Rating"] = df18["Rating"].str.split("/").str[0].astype(float)
cond18 = [df18["Stock"] < 20, df18["Stock"] <= 50]
df18["Stock_Status"] = np.select(cond18, ["Bajo", "Medio"], default="Alto")
print(df18)