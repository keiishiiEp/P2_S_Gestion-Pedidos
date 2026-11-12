from database import SessionLocal
from models import Cliente

def crear_cliente(nombre: str, email: str):
    db = SessionLocal()
    try:
        nuevo_cliente = Cliente(nombre=nombre, email=email)
        db.add(nuevo_cliente)
        db.commit()
        db.refresh(nuevo_cliente)
        return nuevo_cliente
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def obtener_clientes():
    db = SessionLocal()
    try:
        return db.query(Cliente).all()
    finally:
        db.close()

def buscar_cliente_por_id(cliente_id: int):
    db = SessionLocal()
    try:
        return db.query(Cliente).filter(Cliente.id == cliente_id).first()
    finally:
        db.close()