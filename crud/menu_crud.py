from sqlalchemy.orm import Session
from models import Menu, Ingrediente

def crear_menu(db: Session, nombre: str, descripcion:str, ingredientes: list):
    nuevo_menu = Menu(nombre=nombre, descripcion=descripcion)
    nuevo_menu.ingredientes = ingredientes
    db.add(nuevo_menu)
    db.commit()
    db.refresh(nuevo_menu)
    return nuevo_menu

def obtener_menus(db: Session):
    return db.query(Menu).all()

