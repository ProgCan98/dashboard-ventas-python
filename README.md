# Dashboard de Ventas

Proyecto de análisis y visualización de datos de ventas usando Python, pandas y matplotlib.
El dashboard se trabaja en un Jupyter Notebook dentro de VS Code.

---

## Estructura del proyecto

```
dashboard-ventas-python/
├── README.md                        # Esta guía
├── requirements.txt                 # Dependencias Python
├── data/
│   ├── generar_datos_ejemplo.py     # Script que crea el Excel de muestra
│   ├── raw/
│   │   └── ventas_ejemplo.xlsx      # Archivo de entrada (datos originales)
│   └── processed/                   # Datos transformados (se genera al ejecutar)
├── notebooks/
│   └── dashboard_ventas.ipynb       # Dashboard principal (Fase 2)
├── output/                          # Gráficos exportados como PNG
└── src/                             # Utilidades reutilizables (fases futuras)
```

---

## Plan de fases

| Fase | Objetivo | Estado |
|------|----------|--------|
| **Fase 1** | Preparación del entorno y datos de ejemplo | ✅ Completada |
| **Fase 2** | Dashboard en Notebook: carga, limpieza y 3 visualizaciones | ✅ Completada |
| **Fase 3** | Ajuste visual, estilos y exportación de gráficos | ✅ Completada |
| **Fase 4** | Integración con datos reales del cliente | ⏳ Pendiente |

> El README se va completando fase a fase. Al terminar cada una, el estado se actualiza aquí.

---

## Fase 1 — Preparación del entorno y datos de ejemplo

### Objetivo
Dejar el entorno Python listo y contar con un archivo Excel de ventas para trabajar.

---

### Paso 1 · Instalar dependencias

Abrí una terminal en VS Code (`Ctrl + Ñ` o `Ver > Terminal`) y ejecutá:

```bash
pip install -r requirements.txt
```

**Qué instala:**

| Librería    | Versión  | Para qué sirve                              |
|-------------|----------|---------------------------------------------|
| pandas      | 2.2.2    | Cargar, limpiar y transformar los datos      |
| matplotlib  | 3.9.0    | Crear los gráficos del dashboard             |
| openpyxl    | 3.1.2    | Leer y escribir archivos Excel (.xlsx)       |
| numpy       | 1.26.4   | Cálculos numéricos (soporte interno)         |

> **Error frecuente:** Si aparece `pip: command not found` usá `python -m pip install -r requirements.txt`

---

### Paso 2 · Generar el archivo Excel de ejemplo

```bash
python data/generar_datos_ejemplo.py
```

Esto crea `data/raw/ventas_ejemplo.xlsx` con **350 filas** de ventas ficticias del año 2025.

**Columnas del archivo:**

| Columna           | Tipo    | Descripción                                 | Ejemplo              |
|-------------------|---------|---------------------------------------------|----------------------|
| `fecha`           | fecha   | Fecha de la venta                           | 2025-01-01           |
| `producto`        | texto   | Nombre del producto vendido                 | Laptop Pro 15        |
| `categoria`       | texto   | Grupo al que pertenece el producto          | Tecnología           |
| `cantidad`        | entero  | Unidades vendidas en esa transacción        | 3                    |
| `precio_unitario` | decimal | Precio por unidad en esa venta              | 1214.50              |
| `total_venta`     | decimal | `cantidad × precio_unitario`                | 3643.50              |
| `vendedor`        | texto   | Nombre del vendedor                         | Ana Gómez            |
| `sucursal`        | texto   | Sucursal donde se realizó la venta          | Centro               |

> **Nota:** Este archivo es de ejemplo. Cuando el cliente provea sus datos reales, reemplazá `data/raw/ventas_ejemplo.xlsx` respetando exactamente los nombres de columna de la tabla anterior.

---

### Paso 3 · Verificar que el Excel existe

```bash
python -c "import pandas as pd; df = pd.read_excel('data/raw/ventas_ejemplo.xlsx'); print(df.shape)"
```

Deberías ver: `(350, 8)` → 350 filas, 8 columnas. Si aparece ese resultado, la Fase 1 está completa.

---

> **Fase 1 completa.** Próximo paso → [Fase 2](#fase-2--dashboard-en-notebook)

---

## Fase 2 — Dashboard en Notebook

### Objetivo
Construir el dashboard interactivo dentro de VS Code con las tres visualizaciones principales del análisis de ventas.

---

### Qué es un Notebook y cómo funciona

Un Jupyter Notebook (`.ipynb`) combina código Python y resultados visuales en el mismo archivo. En VS Code:
- El código se organiza en **celdas** que se ejecutan de forma independiente.
- Al ejecutar una celda con código matplotlib, el gráfico aparece **directamente debajo** de esa celda.
- No hace falta abrir ningún navegador ni servidor externo: todo ocurre dentro de VS Code.

---

### Requisito previo — Extensión Jupyter

Necesitás tener instalada la extensión **Jupyter** de Microsoft en VS Code.

1. Abrí el panel de Extensiones (`Ctrl + Shift + X`).
2. Buscá `Jupyter` (publicado por Microsoft).
3. Instalá si no lo tenés. VS Code pedirá reiniciar — hacé clic en **Reload**.

---

### Cómo abrir y ejecutar el notebook

1. En VS Code, abrí el archivo `notebooks/dashboard_ventas.ipynb`.
2. En la esquina superior derecha aparece el **selector de kernel** — elegí el mismo intérprete Python con el que instalaste los requirements.
3. Para ejecutar todo de una vez: botón **Run All** (▷▷) en la barra del notebook o `Ctrl + Alt + R`.
4. Para ejecutar celda por celda: `Shift + Enter` en cada celda.

Los gráficos aparecen debajo de sus respectivas celdas y se guardan automáticamente como PNG en `output/`.

---

### Estructura del notebook

| Sección | Descripción |
|---------|-------------|
| Importaciones y configuración | Carga librerías y define rutas de archivos |
| 1. Carga de datos | Lee el Excel y muestra las primeras 5 filas |
| 2. Limpieza y validación | Verifica columnas obligatorias, nulos y tipos |
| 3. Ventas mensuales | Gráfico de barras por mes con etiquetas de valor |
| 4. Top productos por importe | Ranking horizontal de los 8 productos más vendidos |
| 5. Evolución temporal | Línea diaria + media móvil de 7 días |

---

### Errores frecuentes

| Error | Causa probable | Solución |
|-------|---------------|----------|
| `FileNotFoundError: ventas_ejemplo.xlsx` | El Excel no existe | Ejecutar `python data/generar_datos_ejemplo.py` (Fase 1, Paso 2) |
| `ValueError: Columnas faltantes` | El archivo no tiene las columnas requeridas | Verificar nombres de columna contra la tabla de Fase 1 |
| `ModuleNotFoundError: No module named 'pandas'` | Dependencias no instaladas | Ejecutar `pip install -r requirements.txt` |
| `ModuleNotFoundError: No module named 'matplotlib'` en el notebook | El kernel del notebook usa un Python diferente al que tiene los paquetes instalados | Cambiar el kernel al Python correcto (esquina superior derecha del notebook) **o** ejecutar `python -m pip install pandas matplotlib openpyxl numpy` con el Python del kernel. En Python 3.14+, no usar versiones exactas `==2.2.2` en requirements — instalar sin pin de versión. |
| `PermissionError: [Errno 13] Permission denied: ventas_ejemplo.xlsx` | El archivo está abierto en Excel o siendo sincronizado por OneDrive | Cerrar Excel si tiene el archivo abierto **o** pausar la sincronización de OneDrive 2 minutos y volver a ejecutar |
| Kernel no encontrado | Extensión Jupyter faltante o intérprete no seleccionado | Instalar extensión Jupyter y seleccionar el intérprete correcto |
| Gráfico no aparece | Backend de matplotlib incorrecto | Guardá y volvé a abrir el notebook; asegurate de no tener `matplotlib.use('Agg')` activo |

---

> **Fase 2 completa.** Próximo paso → Fase 3: personalizar estilos, colores y preparar la presentación para el cliente.

---

## Fase 3 — Ajuste visual, estilos y exportación de gráficos

### Objetivo
Mejorar la presentación de los gráficos y generar una imagen única con el dashboard completo lista para entregar al cliente.

---

### Mejoras aplicadas

| Mejora | Descripción |
|--------|-------------|
| Grilla sutil | Líneas de guía punteadas con 30% de opacidad en todos los gráficos |
| Mes destacado | El mes con mayor venta se resalta en naranja (`#F18F01`) automáticamente |
| Relleno en tendencia | Área sombreada bajo la media móvil para leer la tendencia de un vistazo |
| Dashboard completo | Celda final genera `output/dashboard_completo.png` con los 3 gráficos en una sola imagen |

---

### Archivos generados en `output/`

| Archivo | Contenido |
|---------|-----------|
| `ventas_mensuales.png` | Barras por mes (mes top en naranja) |
| `top_productos.png` | Ranking horizontal de 8 productos |
| `evolucion_temporal.png` | Línea diaria + media móvil con relleno |
| `dashboard_completo.png` | Los 3 gráficos combinados — **imagen principal para el cliente** |

---

> **Fase 3 completa.** Próximo paso → Fase 4: reemplazar `data/raw/ventas_ejemplo.xlsx` con los datos reales del cliente respetando los nombres de columna de Fase 1.
