# 💪 Duvans Gym — Sistema de Inventario v3.0

> Aplicación de escritorio para el control de suplementos deportivos y de salud.  
> Desarrollada en Python + Tkinter sin dependencias externas.  
> **Algoritmia y Programación · Universidad Autónoma de Occidente · Palmira, Colombia**

---

## 📋 Tabla de contenidos

- [Descripción](#descripción)
- [Características](#características)
- [Requisitos](#requisitos)
- [Cómo ejecutar](#cómo-ejecutar)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Explicación del código](#explicación-del-código)
- [Módulos del sistema](#módulos-del-sistema)
- [Sistema de alertas](#sistema-de-alertas)
- [Seguridad y acceso](#seguridad-y-acceso)
- [Persistencia de datos](#persistencia-de-datos)

---

## Descripción

**Duvans Gym** es un sistema de inventario diseñado para que el personal autorizado de un gimnasio controle en tiempo real el stock de suplementos deportivos y de salud. Resuelve tres problemas comunes de la gestión manual:

| Problema | Solución |
|---|---|
| Sin visibilidad del stock | Tabla en tiempo real con estados de stock |
| Errores humanos en registros | Validación de todos los campos del sistema |
| Sin control de acceso | Login con bloqueo tras 3 intentos fallidos |

---

## Características

- 🔐 **Autenticación segura** — usuario y contraseña, bloqueo automático tras 3 intentos fallidos
- 📋 **Inventario completo** — tabla con nombre, categoría, cantidad y estado de cada producto
- 🔍 **Búsqueda** — por nombre completo o parcial
- ➕ **Agregar stock** — suma unidades a un producto existente
- ➖ **Descontar stock** — resta unidades validando disponibilidad
- ✏️ **Fijar cantidad** — reemplaza el stock con un valor exacto (útil para inventario físico)
- ⚠️ **Alertas de stock bajo** — filtra productos con ≤ 10 unidades o agotados
- 🆕 **Gestión de catálogo** — agrega o elimina productos del inventario
- 💾 **Sin base de datos externa** — toda la información se guarda en archivos `.txt`

---

## Requisitos

- Python 3.x (incluye `tkinter` por defecto)
- **Sin dependencias externas** — no requiere `pip install`

Verifica tu versión de Python:
```bash
python --version
```

---

## Cómo ejecutar

1. Clona el repositorio:
```bash
git clone https://github.com/TU_USUARIO/duvans-gym-inventario.git
cd duvans-gym-inventario
```

2. Ejecuta el archivo principal:
```bash
python duvans_gym_v3.py
```

3. La primera vez que abres la app, el sistema te pedirá **crear un administrador** (usuario y contraseña). A partir del segundo arranque, irás directo al Login.

> **Nota:** Los archivos `admin.txt` e `inventario.txt` se crean automáticamente en la misma carpeta donde está el script.

---

## Estructura del proyecto

```
duvans-gym-inventario/
│
├── duvans_gym_v3.py      # Código fuente principal
├── admin.txt             # Credenciales del administrador (se crea automáticamente)
├── inventario.txt        # Stock de productos (se crea automáticamente)
└── README.md             # Este archivo
```

---

## Explicación del código

### Constantes globales

```python
ARCHIVO_ADMIN      = "admin.txt"
ARCHIVO_INVENTARIO = "inventario.txt"
LIMITE_BAJO_STOCK  = 10
```

Estas tres constantes controlan los nombres de los archivos de datos y el umbral que define cuándo un producto se considera "stock bajo". Cambiar `LIMITE_BAJO_STOCK` ajusta las alertas en todo el sistema automáticamente.

La paleta de colores también está definida como constantes para que el diseño sea fácil de modificar:

```python
COLOR_FONDO    = "#111418"   # Fondo principal oscuro
COLOR_PANEL    = "#1C2128"   # Sidebar y tarjetas
COLOR_ACENTO   = "#F97316"   # Naranja — color de marca
COLOR_PELIGRO  = "#EF4444"   # Rojo — sin stock / errores
COLOR_OK       = "#22C55E"   # Verde — stock suficiente
COLOR_ADVERTENCIA = "#FBBF24" # Amarillo — stock bajo
```

---

### Funciones de inventario

#### `inicializar_inventario()`
Se ejecuta al arrancar la app. Si el archivo `inventario.txt` no existe o está vacío, lo crea con los 8 productos predeterminados (Creatina, Proteína Whey, Aminoácidos, Cafeína, Pre Entreno, Vitamina C, Ginseng, Omega 3), todos con cantidad `0`.

#### `leer_inventario()`
Lee `inventario.txt` línea por línea. Cada línea tiene el formato `clave:cantidad`. Devuelve una lista de diccionarios:
```python
[{"clave": "creatina", "cantidad": 50}, ...]
```

#### `guardar_nueva_cantidad(producto, nueva_cantidad)`
Lee todo el inventario, reescribe el archivo completo cambiando únicamente la cantidad del producto indicado. Este patrón de "leer → modificar → reescribir" es necesario porque los archivos `.txt` no permiten editar una línea en el medio directamente.

#### `agregar_producto_nuevo(nombre_clave, cantidad_inicial)`
Abre el archivo en modo `"a"` (append) y agrega una nueva línea al final. Es la forma más simple de agregar un registro sin leer el archivo completo.

#### `eliminar_producto(clave_eliminar)`
Lee todo el inventario y reescribe el archivo omitiendo la línea del producto a eliminar.

#### `producto_existe(clave)`
Recorre el inventario y retorna `True` si encuentra una clave idéntica. Se usa para evitar duplicados al agregar un producto nuevo.

---

### Funciones de autenticación

#### `existe_administrador()`
Intenta abrir `admin.txt`. Si el archivo no existe o está vacío, retorna `False` y el sistema muestra la pantalla de Registro. Si existe con contenido, retorna `True` y va al Login.

#### `leer_credenciales()`
Lee `admin.txt` y devuelve una tupla `(usuario, contraseña)`. El archivo almacena cada dato en una línea separada.

#### `guardar_credenciales(usuario, contrasena)`
Sobreescribe `admin.txt` con el usuario en la primera línea y la contraseña en la segunda.

---

### Funciones de utilidad

#### `nombre_display(clave)`
Convierte la clave interna al nombre legible:
```python
nombre_display("proteina_whey")  →  "Proteina Whey"
```

#### `estado_stock(cantidad)`
Recibe una cantidad y retorna una tupla con el texto del estado y su color:
```python
estado_stock(0)   →  ("⛔ Sin stock",   "#EF4444")
estado_stock(5)   →  ("⚠ Stock bajo",  "#FBBF24")
estado_stock(50)  →  ("✅ OK",          "#22C55E")
```

---

### Widgets reutilizables

#### `boton(padre, texto, comando, ...)`
Fábrica de botones con estilo de la app. Incluye efectos de hover (cambio de color al pasar el mouse) usando `.bind("<Enter>")` y `.bind("<Leave>")`.

#### `entrada(padre, placeholder, ...)`
Crea un `tk.Entry` dentro de un `tk.Frame` que actúa como borde. Implementa el comportamiento de **placeholder**: muestra texto gris de ayuda que desaparece al hacer clic, y vuelve a aparecer si el campo queda vacío. También resalta el borde en naranja al enfocar el campo.

#### `encabezado(padre, titulo, subtitulo)`
Genera el bloque de título + subtítulo estándar usado en todas las pantallas del menú principal.

---

### Arquitectura de clases (Pantallas)

El sistema usa **herencia de `tk.Frame`** para organizar cada pantalla como una clase independiente.

```
tk.Tk
└── App                    # Ventana principal — controla qué pantalla se muestra

tk.Frame
├── PantallaRegistro       # Primera vez: crear administrador
├── PantallaLogin          # Autenticación
└── PantallaMenu           # Contenedor del menú lateral + área de contenido
    │
    └── PantallaRecargable (base)
        ├── PantallaInventario     # Tabla completa de productos
        ├── PantallaBuscar         # Búsqueda por nombre
        ├── PantallaOperacion      # Agregar / Descontar / Fijar (modo dinámico)
        ├── PantallaBajoStock      # Alertas de stock bajo
        └── PantallaNuevoProducto  # Agregar o eliminar productos del catálogo
```

#### `App` (clase principal)
Hereda de `tk.Tk`. Administra la ventana y tiene el método `mostrar(ClasePantalla)` que destruye la pantalla actual y crea la nueva. En el `__init__` decide si ir a Registro o Login según `existe_administrador()`.

#### `PantallaRecargable`
Clase base que define el método `_recargar()`: destruye todos los widgets hijos y llama `_build()` de nuevo. Las pantallas que necesitan actualizarse (Inventario, Alertas, Nuevo Producto) heredan de esta clase en lugar de `tk.Frame` directamente.

#### `PantallaOperacion`
Una sola clase maneja tres operaciones gracias al parámetro `modo`:
- `"agregar"` → suma unidades
- `"descontar"` → resta unidades con validación de disponibilidad
- `"fijar"` → reemplaza el stock con el valor ingresado

El diccionario `MODOS` controla los textos de título y botón para cada modo, evitando repetir código.

---

## Módulos del sistema

| Módulo | Clase | Descripción |
|---|---|---|
| Inventario completo | `PantallaInventario` | Tabla con todos los productos, categoría, cantidad y estado |
| Buscar producto | `PantallaBuscar` | Búsqueda por nombre completo o parcial |
| Agregar stock | `PantallaOperacion(modo="agregar")` | Suma unidades al stock existente |
| Descontar stock | `PantallaOperacion(modo="descontar")` | Resta unidades, valida que no exceda el stock |
| Fijar cantidad | `PantallaOperacion(modo="fijar")` | Reemplaza el stock con un valor exacto |
| Alertas stock bajo | `PantallaBajoStock` | Lista productos con ≤ 10 unidades o agotados |
| Nuevo producto | `PantallaNuevoProducto` | Agrega o elimina productos del catálogo |

---

## Sistema de alertas

| Estado | Condición | Color |
|---|---|---|
| ✅ OK | > 10 unidades | Verde |
| ⚠ Stock bajo | 1 – 10 unidades | Amarillo |
| ⛔ Sin stock | 0 unidades | Rojo |

El umbral se controla con la constante `LIMITE_BAJO_STOCK = 10`. Para cambiar el umbral de alerta, basta con modificar ese valor.

---

## Seguridad y acceso

- **Registro único:** `admin.txt` solo se crea una vez. Para resetear el administrador hay que borrar ese archivo manualmente.
- **Bloqueo por fuerza bruta:** tras 3 intentos fallidos de login, la aplicación se cierra automáticamente.
- **Validación de formularios:** todos los campos validan en tiempo real — longitud de contraseña, coincidencia de contraseñas, cantidades positivas y disponibilidad de stock.

---

## Persistencia de datos

Los datos se guardan en dos archivos de texto plano en la misma carpeta del script:

**`admin.txt`** — credenciales del administrador:
```
duvan
mi_contrasena
```

**`inventario.txt`** — stock de productos en formato `clave:cantidad`:
```
creatina:50
proteina_whey:12
aminoacidos:0
cafeina:8
pre_entreno:25
vitamina_c:100
ginseng:5
omega_3:30
```

Este diseño no requiere instalar ninguna base de datos y cumple con las restricciones académicas del curso (solo uso de la librería estándar de Python).

---

*Universidad Autónoma de Occidente · Facultad de Ingeniería · Algoritmia y Programación*
