import re
from sqlalchemy import func, or_
from database import SessionLocal
from models import Cliente

def _validar_email(email: str):
    patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(patron, email):
        raise ValueError("El formato del correo electrónico no es válido (ej. usuario@dominio.com).")

def crear_cliente(nombre: str, email: str):
    db = SessionLocal()
    try:
        _validar_email(email)

        existente = db.query(Cliente).filter(func.lower(Cliente.email) == email.lower()).first()
        if existente:
            raise ValueError(f"El correo '{email}' ya está registrado a nombre de {existente.nombre}.")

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

def actualizar_cliente(cliente_id: int, nombre: str, email: str):
    db = SessionLocal()
    try:
        cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
        if not cliente:
            raise ValueError(f"No existe ningún cliente con el ID {cliente_id}.")

        _validar_email(email)

        duplicado = db.query(Cliente).filter(
            Cliente.id != cliente_id,
            func.lower(Cliente.email) == email.lower()
        ).first()
        if duplicado:
            raise ValueError(f"Otro cliente ({duplicado.nombre}) ya utiliza el correo '{email}'.")

        cliente.nombre = nombre
        cliente.email = email
        db.commit()
        db.refresh(cliente)
        return cliente
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def eliminar_cliente(cliente_id: int):
    db = SessionLocal()
    try:
        cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
        if not cliente:
            raise ValueError(f"El cliente con ID {cliente_id} no existe.")

        if cliente.pedidos:
            raise ValueError(
                f"No se puede eliminar a '{cliente.nombre}' porque tiene {len(cliente.pedidos)} pedido(s) registrado(s)."
            )

        db.delete(cliente)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def filtrar_clientes(texto: str = ""):
    db = SessionLocal()
    try:
        query = db.query(Cliente)
        if texto:
            query = query.filter(
                or_(
                    Cliente.nombre.ilike(f"%{texto}%"),
                    Cliente.email.ilike(f"%{texto}%")
                )
            )
        return query.all()
    finally:
        db.close()

def obtener_o_crear_consumidor_final():
    """Garantiza que exista un cliente genérico para ventas rápidas sin registro."""
    db = SessionLocal()
    try:
        email_generico = "consumidor.final@local.cl"
        cliente = db.query(Cliente).filter(Cliente.email == email_generico).first()
        if not cliente:
            cliente = Cliente(nombre="Consumidor Final (Venta Rápida)", email=email_generico)
            db.add(cliente)
            db.commit()
            db.refresh(cliente)
        return cliente
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()