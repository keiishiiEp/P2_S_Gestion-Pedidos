from sqlalchemy.orm import Session
from models import Pedido

def crear_pedido(db: Session, cliente_id: int, descripcion: str, total: float, cantidad_menus: int):
    nuevo_pedido = Pedido(
        cliente_id=cliente_id,
        descripcion=descripcion,
        total=total,
        cantidad_menus=cantidad_menus
    )
    db.add(nuevo_pedido)
    db.commit()
    db.refresh(nuevo_pedido)
    return nuevo_pedido

def obtener_pedidos(db: Session):
    return db.query(Pedido).all()

def obtener_pedidos_por_cliente(db: Session, cliente_id: int):
    return db.query(Pedido).filter(Pedido.cliente_id == cliente_id).all()