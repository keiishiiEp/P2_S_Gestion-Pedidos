from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

menu_ingredientes = Table(
    "menu_ingredientes",
    Base.metadata,
    Column("menu_id", Integer, ForeignKey("menus.id"), primary_key=True),
    Column("ingrediente_id", Integer, ForeignKey("ingredientes.id"), primary_key=True),
    Column("cantidad_requerida", Float, nullable=False, default=1.0),
)

class Ingrediente(Base):
    __tablename__ = "ingredientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, nullable=False)
    tipo = Column(String, nullable=False)
    cantidad = Column(Float, nullable=False)
    unidad_medida = Column(String, nullable=False)
    costo_unitario = Column(Float, nullable=False, default=0.0)

class Menu(Base):
    __tablename__ = "menus"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(String)

    ingredientes = relationship("Ingrediente", secondary=menu_ingredientes, backref="menus")

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    pedidos = relationship("Pedido", back_populates="cliente", cascade="all, delete-orphan")

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    descripcion = Column(String)
    total = Column(Float, nullable=False)
    fecha_creacion = Column(DateTime, default=datetime.now)  # <-- Hora local exacta
    cantidad_menus = Column(Integer, nullable=False)

    cliente = relationship("Cliente", back_populates="pedidos")