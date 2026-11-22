import os
from tkinter import filedialog, messagebox
from sqlalchemy import select
from database import SessionLocal
from models import Menu, Ingrediente, Pedido, Cliente, menu_ingredientes
from datetime import datetime

COSTO_STAFF_DEFAULT = 1500.0
PORCENTAJE_MARGEN = 0.30
PORCENTAJE_IVA = 0.19
CARPETA_BOLETAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "boletas_emitidas")

def _asegurar_carpeta_boletas():
    os.makedirs(CARPETA_BOLETAS, exist_ok=True)
    return CARPETA_BOLETAS

def calcular_desglose_pedido(menu_id: int, cantidad_menus: int = 1, costo_staff_unitario: float = None):
    db = SessionLocal()
    try:
        menu = db.query(Menu).filter(Menu.id == menu_id).first()
        if not menu:
            raise ValueError(f"El menú con ID {menu_id} no existe.")

        stmt = (
            select(
                Ingrediente.id,
                Ingrediente.nombre,
                Ingrediente.cantidad,
                Ingrediente.unidad_medida,
                Ingrediente.costo_unitario,
                menu_ingredientes.c.cantidad_requerida
            )
            .join(menu_ingredientes, Ingrediente.id == menu_ingredientes.c.ingrediente_id)
            .where(menu_ingredientes.c.menu_id == menu_id)
        )
        receta = db.execute(stmt).all()

        if not receta:
            raise ValueError(f"El menú '{menu.nombre}' no tiene ingredientes asignados.")

        costo_ing_unitario = 0.0
        consumo_ingredientes = []

        for item in receta:
            costo_ing_unitario += item.costo_unitario * item.cantidad_requerida
            consumo_ingredientes.append({
                "nombre": item.nombre,
                "unidad_medida": item.unidad_medida,
                "stock_actual": item.cantidad,
                "consumo_total": round(item.cantidad_requerida * cantidad_menus, 3)
            })

        staff_unit = costo_staff_unitario if costo_staff_unitario is not None else COSTO_STAFF_DEFAULT
        costo_produccion_unit = costo_ing_unitario + staff_unit
        precio_neto_unitario = round(costo_produccion_unit * (1 + PORCENTAJE_MARGEN))

        subtotal_neto = round(precio_neto_unitario * cantidad_menus)
        iva = round(subtotal_neto * PORCENTAJE_IVA)
        total_final = subtotal_neto + iva

        return {
            "menu_nombre": menu.nombre,
            "cantidad_menus": cantidad_menus,
            "costo_ingredientes_total": round(costo_ing_unitario * cantidad_menus),
            "costo_staff_total": round(staff_unit * cantidad_menus),
            "precio_neto_unitario": precio_neto_unitario,
            "subtotal_neto": subtotal_neto,
            "iva": iva,
            "total_final": total_final,
            "consumo_ingredientes": consumo_ingredientes
        }
    finally:
        db.close()

from datetime import datetime

def generar_texto_boleta(pedido, cliente, desglose: dict):
    fecha_obj = pedido.fecha_creacion or datetime.now()
    fecha_hora = fecha_obj.strftime("%d/%m/%Y %H:%M:%S")
    return (
        "===========================================\n"
        "            BOLETA ELECTRÓNICA             \n"
        f"               N° {pedido.id:06d}               \n"
        "===========================================\n"
        f"Fecha y Hora : {fecha_hora}\n"
        f"Cliente      : {cliente.nombre} (ID: {cliente.id})\n"
        f"Email        : {cliente.email}\n"
        "-------------------------------------------\n"
        "CANT  MENÚ                   P.UNIT (NETO)\n"
        f" {desglose['cantidad_menus']}x   {desglose['menu_nombre']:<20} ${desglose['precio_neto_unitario']:,.0f}\n"
        "-------------------------------------------\n"
        f"COSTO INGREDIENTES (Ref.) : ${desglose['costo_ingredientes_total']:,.0f}\n"
        f"COSTO STAFF / M.O. (Ref.) : ${desglose['costo_staff_total']:,.0f}\n"
        "-------------------------------------------\n"
        f"MONTO NETO                : ${desglose['subtotal_neto']:,.0f}\n"
        f"IVA (19%)                 : ${desglose['iva']:,.0f}\n"
        f"TOTAL PAGADO              : ${desglose['total_final']:,.0f}\n"
        "===========================================\n"
        "         ¡GRACIAS POR SU COMPRA!           \n"
    )

def reconstruir_boleta_desde_pedido(pedido_id: int) -> str:
    """Reconstruye el formato visual de la boleta a partir de un pedido histórico."""
    db = SessionLocal()
    try:
        pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()
        if not pedido:
            raise ValueError(f"No se encontró la boleta #{pedido_id}.")

        cliente = db.query(Cliente).filter(Cliente.id == pedido.cliente_id).first()
        nombre_cli = cliente.nombre if cliente else f"Cliente #{pedido.cliente_id}"
        email_cli = cliente.email if cliente else "Sin correo"

        neto = round(pedido.total / (1 + PORCENTAJE_IVA))
        iva = round(pedido.total - neto)
        unit_neto = round(neto / pedido.cantidad_menus) if pedido.cantidad_menus > 0 else neto
        
        fecha_obj = pedido.fecha_creacion or datetime.now()
        fecha_hora = fecha_obj.strftime("%d/%m/%Y %H:%M:%S")

        return (
            "===========================================\n"
            "            BOLETA ELECTRÓNICA             \n"
            f"               N° {pedido.id:06d}               \n"
            "===========================================\n"
            f"Fecha y Hora : {fecha_hora}\n"
            f"Cliente      : {nombre_cli} (ID: {pedido.cliente_id})\n"
            f"Email        : {email_cli}\n"
            "-------------------------------------------\n"
            "DETALLE DE COMPRA                          \n"
            f" {pedido.descripcion:<32}\n"
            f" Cantidad: {pedido.cantidad_menus} unid. | Unit. Neto: ${unit_neto:,.0f}\n"
            "-------------------------------------------\n"
            f"MONTO NETO                : ${neto:,.0f}\n"
            f"IVA (19%)                 : ${iva:,.0f}\n"
            f"TOTAL PAGADO              : ${pedido.total:,.0f}\n"
            "===========================================\n"
            "         ¡GRACIAS POR SU COMPRA!           \n"
        )
    finally:
        db.close()

def exportar_boleta_txt(pedido_id: int, texto_boleta: str):
    carpeta = _asegurar_carpeta_boletas()
    ruta = filedialog.asksaveasfilename(
        initialdir=carpeta,
        defaultextension=".txt",
        filetypes=[("Archivo de Texto", "*.txt")],
        initialfile=f"Boleta_{pedido_id:06d}.txt",
        title="Guardar Boleta como TXT"
    )
    if not ruta:
        return
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto_boleta)
    messagebox.showinfo("Descarga Completa", f"Boleta guardada en:\n{ruta}")

def exportar_boleta_pdf(pedido_id: int, texto_boleta: str):
    try:
        from fpdf import FPDF
    except ImportError:
        messagebox.showwarning(
            "Librería faltante",
            "Para exportar a PDF instala fpdf2 ejecutando:\n\npip install fpdf2"
        )
        return
    carpeta = _asegurar_carpeta_boletas()
    ruta = filedialog.asksaveasfilename(
        initialdir=carpeta,
        defaultextension=".pdf",
        filetypes=[("Documento PDF", "*.pdf")],
        initialfile=f"Boleta_{pedido_id:06d}.pdf",
        title="Guardar Boleta como PDF"
    )
    if not ruta:
        return
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto_boleta)
    messagebox.showinfo("Descarga Completa", f"Boleta guardada en:\n{ruta}")
    

    # Crear PDF formato A5
    pdf = FPDF(orientation="P", unit="mm", format=(115, 165))
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=10)

    # Marco
    pdf.set_draw_color(106, 90, 205)
    pdf.set_line_width(0.6)
    pdf.rect(6, 6, 103, 153)

    # Encabezado
    pdf.set_fill_color(52, 34, 92)
    pdf.rect(6, 6, 103, 18, style="F")
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Courier", "B", 12)
    pdf.set_xy(6, 10)
    pdf.cell(103, 5, "SISTEMA DE GESTION GASTRONOMICA", align="C", ln=True)
    pdf.set_font("Courier", "", 9)
    pdf.cell(103, 5, f"COMPROBANTE ELECTRONICO N° {pedido_id:06d}", align="C", ln=True)

    # Cuerpo de la boleta
    pdf.set_text_color(30, 30, 30)
    pdf.set_font("Courier", "", 8.5)
    pdf.set_xy(10, 29)

    for linea in texto_boleta.splitlines():
        if "BOLETA ELECTRÓNICA" in linea or f"N° {pedido_id:06d}" in linea:
            continue
        if "TOTAL PAGADO" in linea:
            pdf.set_font("Courier", "B", 9.5)
            pdf.set_text_color(75, 0, 130)
        else:
            pdf.set_font("Courier", "", 8.5)
            pdf.set_text_color(30, 30, 30)

        pdf.cell(95, 5, linea, ln=True)

    pdf.output(ruta)
    messagebox.showinfo("PDF Generado", f"Boleta PDF descargada en:\n{ruta}")

def guardar_respaldo_automatico(pedido_id: int, texto_boleta: str):
    """Guarda automáticamente la boleta en formato TXT dentro de la carpeta del proyecto."""
    carpeta = _asegurar_carpeta_boletas()
    ruta_txt = os.path.join(carpeta, f"Boleta_{pedido_id:06d}.txt")
    with open(ruta_txt, "w", encoding="utf-8") as f:
        f.write(texto_boleta)
    return ruta_txt