from sqlalchemy import func, select
from database import SessionLocal
from models import Menu, Ingrediente, menu_ingredientes

def crear_menu_con_ingredientes(nombre: str, descripcion: str, ingredientes_data: list):
    db = SessionLocal()
    try:
        existente = db.query(Menu).filter(func.lower(Menu.nombre) == nombre.lower()).first()
        if existente:
            raise ValueError(f"Ya existe un menú registrado con el nombre '{nombre}'.")

        nuevo_menu = Menu(
            nombre=nombre, 
            descripcion=descripcion
        )
        db.add(nuevo_menu)
        db.flush()
        
        for item in ingredientes_data:
            ing = db.query(Ingrediente).filter(Ingrediente.id == item['ingrediente_id']).first()
            if not ing:
                raise ValueError(f"El ingrediente con ID {item['ingrediente_id']} no existe.")
            if item['cantidad_requerida'] <= 0:
                raise ValueError(f"La cantidad requerida para '{ing.nombre}' debe ser mayor a 0.")

            stmt = menu_ingredientes.insert().values(
                menu_id=nuevo_menu.id,
                ingrediente_id=item['ingrediente_id'],
                cantidad_requerida=item['cantidad_requerida']
            )
            db.execute(stmt)
            
        db.commit()
        db.refresh(nuevo_menu)
        return nuevo_menu
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def obtener_detalle_ingredientes_menu(db, menu_id: int):
    stmt = (
        select(
            Ingrediente.id,
            Ingrediente.nombre,
            Ingrediente.unidad_medida,
            menu_ingredientes.c.cantidad_requerida
        )
        .join(menu_ingredientes, Ingrediente.id == menu_ingredientes.c.ingrediente_id)
        .where(menu_ingredientes.c.menu_id == menu_id)
    )
    filas = db.execute(stmt).all()
    return [
        {
            "ingrediente_id": f.id,
            "nombre": f.nombre,
            "unidad_medida": f.unidad_medida,
            "cantidad_requerida": f.cantidad_requerida
        }
        for f in filas
    ]

def obtener_todos_los_menus():
    db = SessionLocal()
    try:
        menus = db.query(Menu).all()
        return [
            {
                "id": m.id,
                "nombre": m.nombre,
                "descripcion": m.descripcion or "",
                "ingredientes": obtener_detalle_ingredientes_menu(db, m.id)
            }
            for m in menus
        ]
    finally:
        db.close()

def obtener_menu_por_id(menu_id: int):
    db = SessionLocal()
    try:
        menu = db.query(Menu).filter(Menu.id == menu_id).first()
        if not menu:
            return None
        return {
            "id": menu.id,
            "nombre": menu.nombre,
            "descripcion": menu.descripcion or "",
            "ingredientes": obtener_detalle_ingredientes_menu(db, menu.id)
        }
    finally:
        db.close()

def actualizar_menu(menu_id: int, nombre: str, descripcion: str, ingredientes_data: list):
    db = SessionLocal()
    try:
        menu = db.query(Menu).filter(Menu.id == menu_id).first()
        if not menu:
            raise ValueError(f"No existe ningún menú con el ID {menu_id}.")

        duplicado = db.query(Menu).filter(
            Menu.id != menu_id,
            func.lower(Menu.nombre) == nombre.lower()
        ).first()
        if duplicado:
            raise ValueError(f"Otro menú ya utiliza el nombre '{nombre}'.")

        menu.nombre = nombre
        menu.descripcion = descripcion

        db.execute(menu_ingredientes.delete().where(menu_ingredientes.c.menu_id == menu_id))
        
        for item in ingredientes_data:
            if item['cantidad_requerida'] <= 0:
                raise ValueError("Las cantidades requeridas deben ser mayores a 0.")
            stmt = menu_ingredientes.insert().values(
                menu_id=menu_id,
                ingrediente_id=item['ingrediente_id'],
                cantidad_requerida=item['cantidad_requerida']
            )
            db.execute(stmt)

        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def eliminar_menu(menu_id: int):
    db = SessionLocal()
    try:
        menu = db.query(Menu).filter(Menu.id == menu_id).first()
        if not menu:
            raise ValueError(f"El menú con ID {menu_id} no existe.")

        db.execute(menu_ingredientes.delete().where(menu_ingredientes.c.menu_id == menu_id))
        db.delete(menu)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def filtrar_menus(nombre_menu: str = "", ingrediente_id: int = None):
    db = SessionLocal()
    try:
        query = db.query(Menu)
        if nombre_menu:
            query = query.filter(Menu.nombre.ilike(f"%{nombre_menu}%"))
        if ingrediente_id:
            query = query.join(menu_ingredientes).filter(menu_ingredientes.c.ingrediente_id == ingrediente_id)

        menus = query.distinct().all()
        return [
            {
                "id": m.id,
                "nombre": m.nombre,
                "descripcion": m.descripcion or "",
                "ingredientes": obtener_detalle_ingredientes_menu(db, m.id)
            }
            for m in menus
        ]
    finally:
        db.close()