from sqlalchemy import func
from database import SessionLocal
from models import Ingrediente

def crear_ingrediente(nombre: str, tipo: str, cantidad: float, unidad_medida: str, costo_unitario: float = 0.0):
    db = SessionLocal()
    try:
        duplicado_exacto = db.query(Ingrediente).filter(
            func.lower(Ingrediente.nombre) == nombre.lower(),
            func.lower(Ingrediente.tipo) == tipo.lower()
        ).first()
        if duplicado_exacto:
            raise ValueError(f"Ya existe el ingrediente '{nombre}' dentro del tipo '{tipo}'.")

        nombre_existente = db.query(Ingrediente).filter(
            func.lower(Ingrediente.nombre) == nombre.lower()
        ).first()
        if nombre_existente:
            raise ValueError(f"El nombre '{nombre}' ya está registrado en el inventario.")

        nuevo_ingrediente = Ingrediente(
            nombre=nombre,
            tipo=tipo,
            cantidad=cantidad,
            unidad_medida=unidad_medida,
            costo_unitario=costo_unitario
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

def obtener_ingrediente_por_id(ingrediente_id: int):
    db = SessionLocal()
    try:
        return db.query(Ingrediente).filter(Ingrediente.id == ingrediente_id).first()
    finally:
        db.close()

def actualizar_ingrediente(ingrediente_id: int, nombre: str, tipo: str, cantidad: float, unidad_medida: str, costo_unitario: float = 0.0):
    db = SessionLocal()
    try:
        ingrediente = db.query(Ingrediente).filter(Ingrediente.id == ingrediente_id).first()
        if not ingrediente:
            raise ValueError("El ingrediente seleccionado no existe.")

        duplicado_exacto = db.query(Ingrediente).filter(
            Ingrediente.id != ingrediente_id,
            func.lower(Ingrediente.nombre) == nombre.lower(),
            func.lower(Ingrediente.tipo) == tipo.lower()
        ).first()
        if duplicado_exacto:
            raise ValueError(f"Ya existe otro ingrediente llamado '{nombre}' de tipo '{tipo}'.")

        nombre_existente = db.query(Ingrediente).filter(
            Ingrediente.id != ingrediente_id,
            func.lower(Ingrediente.nombre) == nombre.lower()
        ).first()
        if nombre_existente:
            raise ValueError(f"Otro ingrediente ya utiliza el nombre '{nombre}'.")

        ingrediente.nombre = nombre
        ingrediente.tipo = tipo
        ingrediente.cantidad = cantidad
        ingrediente.unidad_medida = unidad_medida
        ingrediente.costo_unitario = costo_unitario

        db.commit()
        db.refresh(ingrediente)
        return ingrediente
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def eliminar_ingrediente(ingrediente_id: int):
    db = SessionLocal()
    try:
        ingrediente = db.query(Ingrediente).filter(Ingrediente.id == ingrediente_id).first()
        if not ingrediente:
            raise ValueError("El ingrediente que intentas eliminar no existe.")
        
        if ingrediente.menus:
            nombres_menus = ", ".join([m.nombre for m in ingrediente.menus])
            raise ValueError(f"No se puede eliminar '{ingrediente.nombre}' porque se usa en los menús: {nombres_menus}.")
        
        db.delete(ingrediente)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def filtrar_ingredientes(nombre: str = "", tipo: str = "Todos", condicion_cantidad: str = "Todas", valor_cantidad: float = None):
    db = SessionLocal()
    try:
        query = db.query(Ingrediente)
        if nombre:
            query = query.filter(Ingrediente.nombre.ilike(f"%{nombre}%"))
        if tipo and tipo != "Todos":
            query = query.filter(func.lower(Ingrediente.tipo) == tipo.lower())
        if valor_cantidad is not None:
            if condicion_cantidad == "Menor o igual a (≤)":
                query = query.filter(Ingrediente.cantidad <= valor_cantidad)
            elif condicion_cantidad == "Mayor o igual a (≥)":
                query = query.filter(Ingrediente.cantidad >= valor_cantidad)
            elif condicion_cantidad == "Igual a (=)":
                query = query.filter(Ingrediente.cantidad == valor_cantidad)
        return query.all()
    finally:
        db.close()

def obtener_tipos_unicos():
    db = SessionLocal()
    try:
        tipos = db.query(Ingrediente.tipo).distinct().all()
        return [t[0] for t in tipos if t[0]]
    finally:
        db.close()