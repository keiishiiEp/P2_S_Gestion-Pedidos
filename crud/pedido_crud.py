from sqlalchemy import select
from database import SessionLocal
from models import Pedido, Menu, Ingrediente, menu_ingredientes

def registrar_pedido(cliente_id: int, menu_id: int, cantidad_menus: int, total: float, descripcion: str = ""):
    db = SessionLocal()
    try:
        if cantidad_menus <= 0:
            raise ValueError("La cantidad de menús debe ser mayor a 0.")
        if total < 0:
            raise ValueError("El total a pagar no puede ser negativo.")

        menu = db.query(Menu).filter(Menu.id == menu_id).first()
        if not menu:
            raise ValueError(f"El menú con ID {menu_id} no existe.")

        stmt = (
            select(
                Ingrediente.id,
                Ingrediente.nombre,
                Ingrediente.cantidad,
                Ingrediente.unidad_medida,
                menu_ingredientes.c.cantidad_requerida
            )
            .join(menu_ingredientes, Ingrediente.id == menu_ingredientes.c.ingrediente_id)
            .where(menu_ingredientes.c.menu_id == menu_id)
        )
        receta = db.execute(stmt).all()

        if not receta:
            raise ValueError(f"El menú '{menu.nombre}' no tiene ingredientes asignados.")

        # 1. Verificar que alcance el stock para TODOS los ingredientes del pedido
        faltantes = []
        for item in receta:
            consumo_total = item.cantidad_requerida * cantidad_menus
            if item.cantidad < consumo_total:
                faltantes.append(
                    f"• {item.nombre}: disponible {item.cantidad} {item.unidad_medida}, "
                    f"requerido {consumo_total} {item.unidad_medida}"
                )

        if faltantes:
            detalle = "\n".join(faltantes)
            raise ValueError(f"Stock insuficiente para preparar {cantidad_menus}x '{menu.nombre}':\n\n{detalle}")

        # 2. Descontar stock de cada ingrediente
        for item in receta:
            consumo_total = item.cantidad_requerida * cantidad_menus
            ingrediente_db = db.query(Ingrediente).filter(Ingrediente.id == item.id).first()
            ingrediente_db.cantidad = round(ingrediente_db.cantidad - consumo_total, 4)

        # 3. Registrar el pedido
        desc_final = descripcion.strip() or f"{cantidad_menus}x {menu.nombre}"
        nuevo_pedido = Pedido(
            cliente_id=cliente_id,
            cantidad_menus=cantidad_menus,
            total=total,
            descripcion=desc_final
        )
        db.add(nuevo_pedido)
        db.commit()
        db.refresh(nuevo_pedido)
        return nuevo_pedido
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def obtener_todos_los_pedidos():
    db = SessionLocal()
    try:
        return db.query(Pedido).order_by(Pedido.id.desc()).all()
    finally:
        db.close()