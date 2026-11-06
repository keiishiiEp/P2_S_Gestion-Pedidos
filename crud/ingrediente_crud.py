from sqlalchemy.orm import Session
from models import Ingrediente

def crear_ingrediente(db: Session, nombre: str, tipo: str, cantidad: float, unidad_medida: str):
    nuevo = Ingrediente(nombre=nombre, tipo=tipo, cantidad=cantidad, unidad_medida=unidad_medida)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo 

def obtener_ingredientes(db: Session):
    return db.query(Ingrediente).all()

def actualizar_ingrediente(db: Session, ingrediente_id: int, cantidad: float):
    ingrediente = db.query(Ingrediente).filter(Ingrediente.id == ingrediente_id).first()
    if ingrediente:
        ingrediente.cantidad = cantidad
        db.commit()
    return ingrediente

def eliminar_ingrediente(db: Session, ingrediente_id: int):
    ingrediente = db.query(Ingrediente).filter(Ingrediente.id == ingrediente_id).first()
    if ingrediente:
        db.delete(ingrediente)
        db.commit()
    return ingrediente