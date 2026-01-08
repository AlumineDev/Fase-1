import pandas as pd
df = pd.read_csv("ventas.csv")
df["precio"] = df["cantidad"] * df["precio"]
ingresos_por_producto = df.groupby("producto")["precio"].sum()
print(ingresos_por_producto)
print(df)
ingresos_ordenados = ingresos_por_producto.sort_values(ascending=False)
print("Ingresos ordenados por producto:")
print(ingresos_ordenados)

ingresos_ordenados.to_csv("ingresos_por_producto.csv")
