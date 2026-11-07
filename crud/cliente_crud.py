from sqlalchemy.orm import Session
from models import Cliente 

def crear_cliente(db: Session, nombre: str, email: str):
    nuevo_cliente = Cliente(nombre=nombre, email=email)
    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)
    return nuevo_cliente

def obtener_clientes(db: Session):
    return db.query(Cliente).all()

def actualizar_cliente(db: Session, cliente_id: int, nombre: str, email: str):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if cliente:
        cliente.nombre = nombre
        cliente.email = email
        db.commit()
    return cliente 

def eliminar_cliente(db: Session, cliente_id: int):
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    if cliente: 
        db.delete(cliente)
        db.commit()
    return cliente
        