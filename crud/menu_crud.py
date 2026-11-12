from database import SessionLocal
from models import Menu, menu_ingredientes
from sqlalchemy.orm import joinedload

def crear_menu_con_ingredientes(nombre: str, descripcion: str, ingredientes_data: list):
    db = SessionLocal()
    try:
        nuevo_menu = Menu(
            nombre=nombre, 
            descripcion=descripcion
        )
        db.add(nuevo_menu)
        db.commit()
        db.refresh(nuevo_menu)
        
        for item in ingredientes_data:
            stmt = menu_ingredientes.insert().values(
                menu_id=nuevo_menu.id,
                ingrediente_id=item['ingrediente_id'],
                cantidad_requerida=item['cantidad_requerida']
            )
            db.execute(stmt)
            
        db.commit()
        return nuevo_menu
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def obtener_todos_los_menus():
    db = SessionLocal()
    try:
        return db.query(Menu).options(joinedload(Menu.ingredientes)).all()
    finally:
        db.close()