from database import engine, Base
import models 

def init_db():
    print("Creando tablas en la base de datos...")
    Base.metadata.create_all(bind=engine)
    print("Base de datos e inicialización de tablas completada")

if __name__ == "__main__":
    init_db()

