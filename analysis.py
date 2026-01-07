import csv
import os

# Leer archivo CSV de ventas
csv_path = 'ventas.csv'
with open(csv_path, newline='', encoding='utf-8') as archivo:
    lector = csv.DictReader(archivo)
    
    # Guardar datos en lista
    ventas = list(lector)

# Contar ventas totales por producto
resumen = {}
for venta in ventas:
    producto = venta['producto']
    cantidad = int(venta['cantidad'])
    resumen[producto] = resumen.get(producto, 0) + cantidad

# Mostrar resultados
print("Resumen de ventas por producto:")
for producto, total in resumen.items():
    print(f"{producto}: {total} unidades")
