from datetime import datetime, timedelta
from database import engine, Base, SessionLocal
from models import Cliente, Pedido
from crud.ingrediente_crud import crear_ingrediente
from crud.menu_crud import crear_menu_con_ingredientes
from crud.cliente_crud import crear_cliente
from services import boleta_service
from crud.menu_crud import obtener_todos_los_menus

def cargar_datos_prueba():
    # Asegurar que las tablas existan
    Base.metadata.create_all(bind=engine)
    print("Iniciando carga de datos de prueba...")

    # 1. INGREDIENTES (Usando exactamente las categorías de la interfaz)
    lista_ingredientes = [
        # Proteínas
        ("Vienesa", "Proteína", 120, "unidades", 300.0),
        ("Hamburguesa de vacuno", "Proteína", 80, "unidades", 950.0),
        ("Pollo asado (presa)", "Proteína", 60, "unidades", 1500.0),
        ("Bistec carne de caballo", "Proteína", 50, "unidades", 1800.0),
        ("Pechuga pollo apanada", "Proteína", 60, "unidades", 1200.0),
        ("Nuggets de pollo", "Proteína", 400, "unidades", 90.0),
        ("Handroll pollo queso", "Proteína", 50, "unidades", 1400.0),

        # Cereal / Grano (Panes, masas, arroz, fideos)
        ("Pan de completo", "Cereal / Grano", 120, "unidades", 250.0),
        ("Pan de hamburguesa", "Cereal / Grano", 80, "unidades", 350.0),
        ("Arroz", "Cereal / Grano", 10000, "gramos", 2.0),
        ("Fideos tallarines", "Cereal / Grano", 10000, "gramos", 2.0),
        ("Empanada de pino", "Cereal / Grano", 60, "unidades", 1100.0),
        ("Empanada de queso", "Cereal / Grano", 60, "unidades", 950.0),

        # Vegetales y Frutas
        ("Papas prefritas", "Vegetal", 25000, "gramos", 3.0),
        ("Tomate", "Vegetal", 10000, "gramos", 2.0),
        ("Palta", "Fruta", 8000, "gramos", 5.0),

        # Lácteos y Condimentos
        ("Queso laminado", "Lácteo", 5000, "gramos", 8.0),
        ("Mayonesa", "Condimento / Especia", 5000, "gramos", 3.0),
        ("Caldo de tomate", "Condimento / Especia", 50, "unidades", 400.0),

        # Otros (Bebidas)
        ("Coca-Cola 350ml", "Otro", 100, "unidades", 700.0),
        ("Sprite 350ml", "Otro", 100, "unidades", 700.0),
        ("Fanta 350ml", "Otro", 100, "unidades", 700.0),
    ]

    ing_map = {}
    for nombre, tipo, cant, unidad, costo in lista_ingredientes:
        try:
            ing = crear_ingrediente(nombre, tipo, cant, unidad, costo)
            ing_map[nombre] = ing.id
        except ValueError:
            # Si ya existía en la BD, buscamos su ID
            db = SessionLocal()
            from models import Ingrediente
            existente = db.query(Ingrediente).filter_by(nombre=nombre).first()
            if existente:
                ing_map[nombre] = existente.id
            db.close()

    print(f"✔ {len(ing_map)} ingredientes listos.")

    # 2. MENÚS CON SUS RECETAS
    # Nota: En models.py Menu tiene 'nombre' y 'descripcion'. Si tu vista lee el precio desde
    # la descripción o de otro lado, aquí incluimos descripciones claras y completas.
    lista_menus = [
        ("Completo Italiano", "Pan de completo, vienesa, tomate, palta y mayonesa ($2500)", [
            {"ingrediente_id": ing_map["Pan de completo"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Vienesa"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Tomate"], "cantidad_requerida": 80},
            {"ingrediente_id": ing_map["Palta"], "cantidad_requerida": 80},
            {"ingrediente_id": ing_map["Mayonesa"], "cantidad_requerida": 30},
        ]),
        ("Hamburguesa Italiana", "Hamburguesa de vacuno, pan brioche, tomate, palta y mayonesa ($4500)", [
            {"ingrediente_id": ing_map["Pan de hamburguesa"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Hamburguesa de vacuno"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Tomate"], "cantidad_requerida": 80},
            {"ingrediente_id": ing_map["Palta"], "cantidad_requerida": 80},
            {"ingrediente_id": ing_map["Mayonesa"], "cantidad_requerida": 30},
        ]),
        ("Papas Fritas Medianas", "Porción de papas fritas crujientes ($2500)", [
            {"ingrediente_id": ing_map["Papas prefritas"], "cantidad_requerida": 300},
            {"ingrediente_id": ing_map["Mayonesa"], "cantidad_requerida": 30},
        ]),
        ("Salchipapas", "Papas fritas con vienesas trozadas y aderezos ($3800)", [
            {"ingrediente_id": ing_map["Papas prefritas"], "cantidad_requerida": 300},
            {"ingrediente_id": ing_map["Vienesa"], "cantidad_requerida": 2},
            {"ingrediente_id": ing_map["Mayonesa"], "cantidad_requerida": 30},
        ]),
        ("Handroll Pollo Queso", "Roll frito relleno de pollo, queso crema y cebollín ($3500)", [
            {"ingrediente_id": ing_map["Handroll pollo queso"], "cantidad_requerida": 1},
        ]),
        ("Pollo Asado con Arroz", "Cuarto de pollo asado acompañado de arroz graneado ($5500)", [
            {"ingrediente_id": ing_map["Pollo asado (presa)"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Arroz"], "cantidad_requerida": 200},
        ]),
        ("Pollo Asado con Fideos", "Cuarto de pollo asado acompañado de tallarines ($5500)", [
            {"ingrediente_id": ing_map["Pollo asado (presa)"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Fideos tallarines"], "cantidad_requerida": 200},
        ]),
        ("Pollo Asado con Papas Fritas", "Cuarto de pollo asado con porción de papas fritas ($5900)", [
            {"ingrediente_id": ing_map["Pollo asado (presa)"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Papas prefritas"], "cantidad_requerida": 250},
        ]),
        ("Bistec de Caballo con Arroz", "Bistec de carne de caballo a la plancha con arroz ($6500)", [
            {"ingrediente_id": ing_map["Bistec carne de caballo"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Arroz"], "cantidad_requerida": 200},
        ]),
        ("Bistec de Caballo con Fideos", "Bistec de carne de caballo a la plancha con tallarines ($6500)", [
            {"ingrediente_id": ing_map["Bistec carne de caballo"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Fideos tallarines"], "cantidad_requerida": 200},
        ]),
        ("Bistec de Caballo con Papas Fritas", "Bistec de carne de caballo con papas fritas ($6900)", [
            {"ingrediente_id": ing_map["Bistec carne de caballo"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Papas prefritas"], "cantidad_requerida": 250},
        ]),
        ("Pollo Apanado con Papas Fritas", "Pechuga de pollo apanada crujiente con papas fritas ($5500)", [
            {"ingrediente_id": ing_map["Pechuga pollo apanada"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Papas prefritas"], "cantidad_requerida": 250},
        ]),
        ("Porción de Nuggets (8 unid.)", "8 nuggets de pollo acompañados de mayonesa ($3200)", [
            {"ingrediente_id": ing_map["Nuggets de pollo"], "cantidad_requerida": 8},
            {"ingrediente_id": ing_map["Mayonesa"], "cantidad_requerida": 30},
        ]),
        ("Sopa de Tomate", "Sopa caliente preparada con tomates frescos ($2800)", [
            {"ingrediente_id": ing_map["Caldo de tomate"], "cantidad_requerida": 1},
            {"ingrediente_id": ing_map["Tomate"], "cantidad_requerida": 150},
        ]),
        ("Empanada de Pino", "Empanada tradicional horneada de pino ($2200)", [
            {"ingrediente_id": ing_map["Empanada de pino"], "cantidad_requerida": 1},
        ]),
        ("Empanada de Queso", "Empanada frita rellena de queso derretido ($2000)", [
            {"ingrediente_id": ing_map["Empanada de queso"], "cantidad_requerida": 1},
        ]),
        ("Coca-Cola Lata 350ml", "Bebida gaseosa Coca-Cola fría ($1500)", [
            {"ingrediente_id": ing_map["Coca-Cola 350ml"], "cantidad_requerida": 1},
        ]),
        ("Sprite Lata 350ml", "Bebida gaseosa Sprite fría ($1500)", [
            {"ingrediente_id": ing_map["Sprite 350ml"], "cantidad_requerida": 1},
        ]),
        ("Fanta Lata 350ml", "Bebida gaseosa Fanta fría ($1500)", [
            {"ingrediente_id": ing_map["Fanta 350ml"], "cantidad_requerida": 1},
        ]),
    ]

    menus_creados = 0
    for nombre, desc, receta in lista_menus:
        try:
            crear_menu_con_ingredientes(nombre, desc, receta)
            menus_creados += 1
        except ValueError:
            pass

    print(f"✔ {menus_creados} menús nuevos creados.")

    # 3. CLIENTES DE PRUEBA
    lista_clientes = [
        ("Camila Muñoz", "camila.munoz@correo.cl"),
        ("Matías Rojas", "matias.rojas@correo.cl"),
        ("Valentina Silva", "valentina.silva@correo.cl"),
        ("Sebastián Torres", "sebastian.torres@correo.cl"),
    ]

    clientes_ids = []
    for nombre, email in lista_clientes:
        try:
            c = crear_cliente(nombre, email)
            clientes_ids.append(c.id)
        except Exception:
            db = SessionLocal()
            existente = db.query(Cliente).filter_by(email=email).first()
            if existente:
                clientes_ids.append(existente.id)
            db.close()

    print(f"✔ {len(clientes_ids)} clientes registrados.")

    # 4. PEDIDOS HISTÓRICOS (Calculados con el motor real de boleta_service)

    db = SessionLocal()
    try:
        if db.query(Pedido).count() == 0 and clientes_ids:
            menus_dict = {m["nombre"]: m["id"] for m in obtener_todos_los_menus()}
            ahora = datetime.now()

            historial = [
                (clientes_ids[0], "Completo Italiano", 2, ahora - timedelta(days=3)),
                (clientes_ids[1], "Hamburguesa Italiana", 2, ahora - timedelta(days=2)),
                (clientes_ids[2], "Pollo Asado con Papas Fritas", 1, ahora - timedelta(days=2)),
                (clientes_ids[0], "Bistec de Caballo con Arroz", 2, ahora - timedelta(days=1)),
                (clientes_ids[3], "Salchipapas", 2, ahora - timedelta(days=1)),
                (clientes_ids[1], "Empanada de Pino", 3, ahora),
                (clientes_ids[2], "Handroll Pollo Queso", 2, ahora),
            ]

            for c_id, nombre_menu, cant, fecha in historial:
                m_id = menus_dict.get(nombre_menu)
                if m_id:
                    desglose = boleta_service.calcular_desglose_pedido(menu_id=m_id, cantidad_menus=cant)
                    db.add(Pedido(
                        cliente_id=c_id,
                        descripcion=nombre_menu,
                        total=desglose["total_final"],
                        cantidad_menus=cant,
                        fecha_creacion=fecha
                    ))
            db.commit()
            print("✔ 7 pedidos históricos insertados con cálculo real de boleta.")
    finally:
        db.close()

    print("\n¡Base de datos lista! Ejecuta 'python app.py' para ver todos los datos en la interfaz.")

if __name__ == "__main__":
    cargar_datos_prueba()