import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime
from sqlalchemy import select
from database import SessionLocal
from models import Pedido, Menu, Ingrediente, menu_ingredientes

def obtener_datos_ventas_por_fecha(filtro="Diario"):
    db = SessionLocal()
    try:
        pedidos = db.query(Pedido).all()
        ahora = datetime.now()
        conteo = {}

        for p in pedidos:
            fecha = p.fecha_creacion
            if not fecha:
                continue

            if filtro == "Diario" and (ahora - fecha).days <= 7:
                clave = fecha.strftime("%Y-%m-%d")
            elif filtro == "Semanal" and (ahora - fecha).days <= 30:
                clave = f"Semana {fecha.isocalendar()[1]}"
            elif filtro == "Mensual" and (ahora - fecha).days <= 365:
                clave = fecha.strftime("%Y-%m")
            elif filtro == "Anual":
                clave = fecha.strftime("%Y")
            else:
                continue

            conteo[clave] = conteo.get(clave, 0) + p.total

        return conteo
    finally:
        db.close()

def obtener_datos_menus_mas_vendidos():
    db = SessionLocal()
    try:
        pedidos = db.query(Pedido).all()
        conteo = {}
        for p in pedidos:
            if p.descripcion:
                conteo[p.descripcion] = conteo.get(p.descripcion, 0) + p.cantidad_menus
        return conteo
    finally:
        db.close()

def obtener_datos_uso_ingredientes():
    db = SessionLocal()
    try:
        pedidos = db.query(Pedido).all()
        uso_ingredientes = {}

        for p in pedidos:
            menus = db.query(Menu).all()
            menu_encontrado = next((m for m in menus if m.nombre in (p.descripcion or "")), None)
            
            if menu_encontrado:
                stmt = (
                    select(Ingrediente.nombre, menu_ingredientes.c.cantidad_requerida)
                    .join(menu_ingredientes, Ingrediente.id == menu_ingredientes.c.ingrediente_id)
                    .where(menu_ingredientes.c.menu_id == menu_encontrado.id)
                )
                receta = db.execute(stmt).all()
                for nombre_ing, cant_req in receta:
                    uso_ingredientes[nombre_ing] = uso_ingredientes.get(nombre_ing, 0) + (cant_req * p.cantidad_menus)

        if not uso_ingredientes:
            todos_ing = db.query(Ingrediente).all()
            uso_ingredientes = {ing.nombre: 0 for ing in todos_ing}

        return uso_ingredientes
    finally:
        db.close()

def renderizar_grafico(tipo_grafico, frame_destino, filtro_fecha="Diario"):
    for widget in frame_destino.winfo_children():
        widget.destroy()

    fig, ax = plt.subplots(figsize=(6.5, 4), dpi=100)
    
    fig.patch.set_facecolor("#2B1B4E")
    ax.set_facecolor("#1A112E")
    ax.tick_params(colors="#E6E6FA", labelsize=9)
    ax.xaxis.label.set_color("#E6E6FA")
    ax.yaxis.label.set_color("#E6E6FA")
    ax.title.set_color("#FFFFFF")
    for spine in ax.spines.values():
        spine.set_color("#9370DB")

    if tipo_grafico == "Ventas por fecha":
        datos = obtener_datos_ventas_por_fecha(filtro_fecha)
        titulo = f"Ventas ({filtro_fecha})"
        eje_y = "Monto Total ($)"
    elif tipo_grafico == "Menús más vendidos":
        datos = obtener_datos_menus_mas_vendidos()
        titulo = "Menús Más Vendidos"
        eje_y = "Cantidad Vendida"
    else:
        datos = obtener_datos_uso_ingredientes()
        titulo = "Uso de Ingredientes en Pedidos"
        eje_y = "Cantidad Consumida"

    if not datos:
        ax.text(0.5, 0.5, "Sin datos registrados para mostrar", color="#E6E6FA",
                fontsize=12, horizontalalignment='center', verticalalignment='center')
    else:
        etiquetas = list(datos.keys())
        valores = list(datos.values())
        ax.bar(etiquetas, valores, color="#9370DB", edgecolor="#BA55D3")
        ax.set_title(titulo, fontweight="bold", pad=12)
        ax.set_ylabel(eje_y)
        plt.xticks(rotation=20, ha='right')

    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=frame_destino)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)