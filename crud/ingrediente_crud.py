from database import SessionLocal
from models import Ingrediente

def crear_ingrediente(nombre: str, tipo: str, cantidad: float, unidad_medida: str):
    db = SessionLocal()
    try:
        nuevo_ingrediente = Ingrediente(
            nombre=nombre,
            tipo=tipo,
            cantidad=cantidad,
            unidad_medida=unidad_medida
        )
        db.add(nuevo_ingrediente)
        db.commit()
        db.refresh(nuevo_ingrediente)
        return nuevo_ingrediente
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def obtener_todos_los_ingredientes():
    db = SessionLocal()
    try:
        return db.query(Ingrediente).all()
    finally:
        db.close()