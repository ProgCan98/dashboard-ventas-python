"""
Genera el archivo ventas_ejemplo.xlsx con datos ficticios de ventas para el año 2025.
Ejecutar una sola vez desde la raíz del proyecto:
    python data/generar_datos_ejemplo.py
"""

import random
from datetime import date, timedelta

import pandas as pd

random.seed(42)

PRODUCTOS = {
    "Laptop Pro 15":      ("Tecnología",   1200.00),
    "Mouse Inalámbrico":  ("Tecnología",     25.00),
    "Teclado Mecánico":   ("Tecnología",     89.00),
    "Monitor 24\"":       ("Tecnología",    350.00),
    "Silla Ergonómica":   ("Oficina",       280.00),
    "Escritorio Plegable":("Oficina",       150.00),
    "Lámpara LED":        ("Oficina",        35.00),
    "Auriculares BT":     ("Tecnología",     75.00),
    "Webcam HD":          ("Tecnología",     55.00),
    "Agenda 2025":        ("Papelería",       8.00),
    "Resma de Papel":     ("Papelería",       6.50),
    "Bolígrafos x10":     ("Papelería",       4.00),
}

VENDEDORES  = ["Ana Gómez", "Carlos Ruiz", "María López", "Juan Pérez", "Sofía Torres"]
SUCURSALES  = ["Centro", "Norte", "Sur"]

START = date(2025, 1, 1)
END   = date(2025, 12, 31)
DIAS  = (END - START).days + 1

filas = []
for _ in range(350):
    dia        = START + timedelta(days=random.randint(0, DIAS - 1))
    producto   = random.choice(list(PRODUCTOS.keys()))
    categoria, precio_base = PRODUCTOS[producto]
    cantidad   = random.randint(1, 10)
    precio     = round(precio_base * random.uniform(0.95, 1.05), 2)
    total      = round(cantidad * precio, 2)

    filas.append({
        "fecha":           dia,
        "producto":        producto,
        "categoria":       categoria,
        "cantidad":        cantidad,
        "precio_unitario": precio,
        "total_venta":     total,
        "vendedor":        random.choice(VENDEDORES),
        "sucursal":        random.choice(SUCURSALES),
    })

df = pd.DataFrame(filas).sort_values("fecha").reset_index(drop=True)

ruta = "data/raw/ventas_ejemplo.xlsx"
df.to_excel(ruta, index=False)
print(f"Archivo generado: {ruta}  ({len(df)} filas)")
print(df.head(5).to_string())
