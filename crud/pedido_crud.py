from database import SessionLocal
from models import Pedido

def registrar_pedido(cliente_id: int, cantidad_menus: int, total: float, descripcion: str = "Compra simulada"):
    db = SessionLocal()
    try:
        nuevo_pedido = Pedido(
            cliente_id=cliente_id,
            cantidad_menus=cantidad_menus,
            total=total,
            descripcion=descripcion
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
        return db.query(Pedido).all()
    finally:
        db.close()