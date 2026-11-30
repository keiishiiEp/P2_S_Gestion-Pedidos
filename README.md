# Sistema de Gestión de Clientes y Pedidos en un Restaurante

Aplicación de escritorio desarrollada en Python para la gestión integral de un restaurante. Permite administrar el inventario de ingredientes, creación de menús con recetas asociadas, registro de clientes, simulación del proceso de compra con emisión de boletas y visualización de estadísticas del negocio.

---

## Integrantes del Equipo
* **María Henríquez Cayuqueo** – Arquitectura Base, Modelos ORM (SQLAlchemy), Capa CRUD y Documentación.
* **Keisy Epul Landero** – Interfaz Gráfica (`app.py`, vistas modulares en `views/`) y Servicio de Boletas.
* **Josefa Duarte Inostroza** – Módulo de Estadísticas (`graficos.py`), Visualización de Datos y Diagrama UML.

---

## Tecnologías y Bibliotecas Utilizadas
* **Lenguaje:** Python 3.10 o superior
* **Interfaz Gráfica (GUI):** `customtkinter`, `tkinter`
* **ORM y Base de Datos:** `SQLAlchemy` con `SQLite`
* **Análisis y Gráficos:** `matplotlib`

---

## Estructura del Proyecto

```text
P2_S_Gestion-Pedidos/
├── main.py                     # Script inicializador para crear las tablas en SQLite
├── database.py                 # Configuración del motor SQLite, sesión y Base declarativa
├── models.py                   # Modelos ORM (Ingrediente, Menu, Cliente, Pedido) y tabla intermedia
├── app.py                      # Ventana principal de la interfaz gráfica y navegación lateral
├── graficos.py                 # Lógica de consultas y renderizado de gráficos con Matplotlib
├── README.md                   # Documentación oficial y guía de ejecución del proyecto
├── .gitignore                  # Reglas para excluir archivos temporales y bases de datos locales
├── crud/                       # Operaciones CRUD (Crear, Leer, Actualizar, Eliminar)
│   ├── cliente_crud.py         # Persistencia y validaciones de clientes
│   ├── ingrediente_crud.py     # Persistencia del inventario de ingredientes
│   ├── menu_crud.py            # Creación y consulta de menús con sus ingredientes
│   └── pedido_crud.py          # Registro y consulta de pedidos por cliente
├── services/                   # Servicios de lógica de negocio
│   └── boleta_service.py       # Generación y formato de boletas de compra
├── views/                      # Módulos visuales de la interfaz gráfica
│   ├── __init__.py
│   ├── clientes_view.py        # Vista de administración de clientes
│   ├── ingredientes_view.py    # Vista de gestión de stock e ingredientes
│   ├── menus_view.py           # Vista de creación y listado de menús
│   ├── compra_view.py          # Panel de compra y carrito de pedidos
│   ├── boletas_view.py         # Historial de pedidos y visualización de boletas
│   └── graficos_view.py        # Vista interactiva de estadísticas
└── docs/                       # Documentación y Diagrama UML del sistema
```

---

## Descripción de Módulos y Funcionalidades

1. **Capa de Datos y ORM (`database.py`, `models.py`):**
   * Define las entidades principales (`Ingrediente`, `Menu`, `Cliente`, `Pedido`) y la relación muchos-a-muchos mediante la tabla intermedia `menu_ingredientes` (con `cantidad_requerida`).
   * Implementa restricciones de unicidad (`email` de cliente y `nombre` de ingrediente) y borrado en cascada entre clientes y pedidos.

2. **Capa CRUD (`crud/`):**
   * Encapsula todas las transacciones contra la base de datos SQLite utilizando sesiones de SQLAlchemy para garantizar la integridad de los datos.

3. **Interfaz Gráfica Modular (`app.py` y `views/`):**
   * Implementa una interfaz moderna en modo oscuro (`Dark`) con navegación lateral dividida en 6 secciones:
     * **Clientes (`clientes_view.py`):** Registro, edición, listado y eliminación de clientes.
     * **Ingredientes (`ingredientes_view.py`):** Control de inventario (nombre, tipo, cantidad, unidad de medida y costo unitario).
     * **Gestión de Menús (`menus_view.py`):** Creación de platos asociando múltiples ingredientes existentes.
     * **Panel de Compra (`compra_view.py`):** Selección de cliente, armado de pedido y generación de boleta mediante `boleta_service.py`.
     * **Boletas y Pedidos (`boletas_view.py`):** Consulta del historial de ventas y detalles de cada pedido.
     * **Estadísticas (`graficos_view.py`):** Panel de visualización de métricas del restaurante.

4. **Estadísticas y Gráficos (`graficos.py`):**
   * Genera gráficos de barras integrados en la interfaz utilizando `FigureCanvasTkAgg`:
     * **Ventas por fecha:** Filtrable por rango **Diario** (últimos 7 días), **Semanal** (últimos 30 días), **Mensual** (último año) y **Anual**.
     * **Menús más vendidos:** Comparativa de unidades vendidas por menú.
     * **Uso de ingredientes en pedidos:** Cálculo automático del consumo de insumos basado en las recetas de los pedidos realizados.

---

## Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/keiishiiEp/P2_S_Gestion-Pedidos.git](https://github.com/keiishiiEp/P2_S_Gestion-Pedidos.git)
   cd P2_S_Gestion-Pedidos
   ```

2. **Instalar las dependencias necesarias:**
   ```bash
   pip install sqlalchemy customtkinter matplotlib
   ```

3. **Inicializar la base de datos (primera ejecución):**
   Ejecuta `main.py` para generar el archivo local `restaurante.db` con todas las tablas y relaciones:
   ```bash
   python main.py
   ```

4. **Ejecutar la aplicación gráfica:**
   Una vez creada la base de datos, inicia la interfaz principal:
   ```bash
   python app.py
   ```

> **Nota:** Si se realizan modificaciones en la estructura de las tablas (`models.py`), se debe eliminar el archivo local `restaurante.db` y volver a ejecutar `python main.py` antes de iniciar `app.py`.