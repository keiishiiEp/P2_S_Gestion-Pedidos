import customtkinter as ctk
from tkinter import messagebox, ttk
from crud import ingrediente_crud

# Listas estándar centralizadas para evitar diferencias de mayúsculas o tipeo
TIPOS_INGREDIENTE = [
    "Vegetal",
    "Proteína",
    "Lácteo",
    "Cereal / Grano",
    "Fruta",
    "Condimento / Especia",
    "Aceite / Grasa",
    "Otro"
]

UNIDADES_MEDIDA = [
    "kg",
    "g",
    "lt",
    "ml",
    "unid"
]

class IngredientesView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")

        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  CONTROL DE INGREDIENTES & COSTOS  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(12, 8))
        
        # --- Contenedor sup---
        top_container = ctk.CTkFrame(self, fg_color="transparent")
        top_container.pack(fill="x", padx=40, pady=4)

        # 1. Panel izq: Datos de los ingredientes
        card_datos = ctk.CTkFrame(top_container, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_datos.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        lbl_datos_sub = ctk.CTkLabel(card_datos, text="✧ Datos del Ingrediente ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_datos_sub.pack(pady=(10, 6))
        
        self.entry_nombre = ctk.CTkEntry(
            card_datos, placeholder_text="  Nombre del Ingrediente...", 
            width=360, height=32, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", corner_radius=8
        )
        self.entry_nombre.pack(pady=4, padx=20)
        
        # COMBOBOX Para tipo de ingrediente
        self.combo_tipo = ctk.CTkComboBox(
            card_datos, values=TIPOS_INGREDIENTE,
            width=360, height=32, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", button_color="#9370DB", button_hover_color="#BA55D3",
            corner_radius=8, state="readonly"
        )
        self.combo_tipo.set(TIPOS_INGREDIENTE[0])
        self.combo_tipo.pack(pady=4, padx=20)
        
        # Fila con Cantidad, ComboBox Unidad y Costo Unitario ($)
        ing_row = ctk.CTkFrame(card_datos, fg_color="transparent")
        ing_row.pack(pady=4, padx=20)
        
        self.entry_cantidad = ctk.CTkEntry(
            ing_row, placeholder_text="  Cantidad...", 
            width=110, height=32, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", corner_radius=8
        )
        self.entry_cantidad.pack(side="left", padx=(0, 8))
        
        # COMBOBOX para unidad de medida
        self.combo_unidad = ctk.CTkComboBox(
            ing_row, values=UNIDADES_MEDIDA,
            width=115, height=32, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", button_color="#9370DB", button_hover_color="#BA55D3",
            corner_radius=8, state="readonly"
        )
        self.combo_unidad.set(UNIDADES_MEDIDA[0])
        self.combo_unidad.pack(side="left", padx=(0, 8))

        self.entry_costo = ctk.CTkEntry(
            ing_row, placeholder_text="  Costo Unit. ($)", 
            width=119, height=32, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", corner_radius=8
        )
        self.entry_costo.pack(side="left")
        
        btn_left_row = ctk.CTkFrame(card_datos, fg_color="transparent")
        btn_left_row.pack(pady=(10, 14))

        self.btn_guardar = ctk.CTkButton(
            btn_left_row, text="Registrar", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=185, height=34, corner_radius=8,
            command=self.guardar_ingrediente
        )
        self.btn_guardar.pack(side="left", padx=(0, 10))

        btn_limpiar = ctk.CTkButton(
            btn_left_row, text="Limpiar", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=165, height=34, corner_radius=8,
            command=self.limpiar_formulario
        )
        btn_limpiar.pack(side="left")

        # 2. Panel der: Operaciones
        card_acciones_id = ctk.CTkFrame(top_container, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_acciones_id.pack(side="right", fill="both", padx=(10, 0))

        lbl_id_sub = ctk.CTkLabel(card_acciones_id, text="✧ Acciones ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_id_sub.pack(pady=(10, 6), padx=25)

        id_search_row = ctk.CTkFrame(card_acciones_id, fg_color="transparent")
        id_search_row.pack(pady=4, padx=25)

        self.entry_id = ctk.CTkEntry(
            id_search_row, placeholder_text="ID", 
            width=115, height=32, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", corner_radius=8, justify="center"
        )
        self.entry_id.pack(side="left", padx=(0, 8))

        btn_buscar_id = ctk.CTkButton(
            id_search_row, text="Buscar", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=90, height=32, corner_radius=8,
            command=self.buscar_por_id
        )
        btn_buscar_id.pack(side="left")

        self.btn_editar = ctk.CTkButton(
            card_acciones_id, text="Modificar", 
            fg_color="#4682B4", hover_color="#5A9BD5", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=213, height=34, corner_radius=8,
            command=self.actualizar_ingrediente
        )
        self.btn_editar.pack(pady=5, padx=25)

        self.btn_eliminar = ctk.CTkButton(
            card_acciones_id, text="Eliminar", 
            fg_color="#B22222", hover_color="#DC143C", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=213, height=34, corner_radius=8,
            command=self.eliminar_ingrediente
        )
        self.btn_eliminar.pack(pady=(5, 14), padx=25)

        # --- Tarjeta inf: Filtros y listados ---
        card_lista = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_lista.pack(fill="both", expand=True, padx=40, pady=(6, 12))
        
        lbl_lista_sub = ctk.CTkLabel(card_lista, text="✧ Inventario Actual & Filtros ✧", text_color="#D8BFD8", font=("Courier New", 12, "bold"))
        lbl_lista_sub.pack(pady=(8, 4))

        filter_frame = ctk.CTkFrame(card_lista, fg_color="#261844", corner_radius=8)
        filter_frame.pack(fill="x", padx=18, pady=(2, 8))

        self.entry_filtro_nombre = ctk.CTkEntry(
            filter_frame, placeholder_text="🔍 Nombre...", 
            width=140, height=30, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#523B8C", corner_radius=6
        )
        self.entry_filtro_nombre.pack(side="left", padx=(10, 6), pady=6)

        # Filtro usando la misma lista estándar de categorías
        self.combo_filtro_tipo = ctk.CTkOptionMenu(
            filter_frame, values=["Todos"] + TIPOS_INGREDIENTE,
            width=145, height=30, fg_color="#1A112E", button_color="#4E3380",
            button_hover_color="#6A5ACD", text_color="#E6E6FA", corner_radius=6
        )
        self.combo_filtro_tipo.set("Todos")
        self.combo_filtro_tipo.pack(side="left", padx=6, pady=6)

        self.combo_filtro_cant = ctk.CTkOptionMenu(
            filter_frame, values=["Todas", "Menor o igual a (≤)", "Mayor o igual a (≥)", "Igual a (=)"],
            width=155, height=30, fg_color="#1A112E", button_color="#4E3380",
            button_hover_color="#6A5ACD", text_color="#E6E6FA", corner_radius=6
        )
        self.combo_filtro_cant.set("Todas")
        self.combo_filtro_cant.pack(side="left", padx=6, pady=6)

        self.entry_filtro_cant = ctk.CTkEntry(
            filter_frame, placeholder_text="Cant...", 
            width=75, height=30, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#523B8C", corner_radius=6, justify="center"
        )
        self.entry_filtro_cant.pack(side="left", padx=6, pady=6)

        btn_filtrar = ctk.CTkButton(
            filter_frame, text="Filtrar", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=80, height=30, corner_radius=6,
            command=self.aplicar_filtros
        )
        btn_filtrar.pack(side="left", padx=(6, 4), pady=6)

        btn_reset_filtro = ctk.CTkButton(
            filter_frame, text="Ver Todos", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=85, height=30, corner_radius=6,
            command=self.resetear_filtros
        )
        btn_reset_filtro.pack(side="left", padx=(4, 10), pady=6)
        
        self._configurar_estilo_tabla()

        columnas = ("id", "nombre", "tipo", "cantidad", "unidad", "costo")
        self.tree = ttk.Treeview(card_lista, columns=columnas, show="headings", height=6, style="Custom.Treeview")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("nombre", text="Nombre")
        self.tree.heading("tipo", text="Tipo")
        self.tree.heading("cantidad", text="Stock")
        self.tree.heading("unidad", text="Unidad")
        self.tree.heading("costo", text="Costo Unit. ($)")

        self.tree.column("id", width=45, anchor="center")
        self.tree.column("nombre", width=165, anchor="w")
        self.tree.column("tipo", width=130, anchor="w")
        self.tree.column("cantidad", width=80, anchor="center")
        self.tree.column("unidad", width=80, anchor="center")
        self.tree.column("costo", width=105, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=18, pady=(2, 12))
        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_fila)
        
        self.cargar_ingredientes()

    def _configurar_estilo_tabla(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Custom.Treeview",
            background="#1A112E",
            foreground="#E6E6FA",
            rowheight=25,
            fieldbackground="#1A112E",
            borderwidth=0,
            font=("Courier New", 10)
        )
        style.configure(
            "Custom.Treeview.Heading",
            background="#4E3380",
            foreground="#FFFFFF",
            relief="flat",
            font=("Courier New", 10, "bold")
        )
        style.map("Custom.Treeview", background=[("selected", "#9370DB")])

    def aplicar_filtros(self):
        try:
            nombre = self.entry_filtro_nombre.get().strip()
            tipo = self.combo_filtro_tipo.get()
            condicion_cant = self.combo_filtro_cant.get()
            cant_str = self.entry_filtro_cant.get().strip()

            valor_cant = None
            if condicion_cant != "Todas":
                if not cant_str:
                    messagebox.showwarning("Filtro", "Ingresa un valor numérico para filtrar por cantidad.")
                    return
                try:
                    valor_cant = float(cant_str)
                except ValueError:
                    messagebox.showwarning("Filtro", "La cantidad del filtro debe ser un número válido.")
                    return

            resultados = ingrediente_crud.filtrar_ingredientes(
                nombre=nombre, tipo=tipo, condicion_cantidad=condicion_cant, valor_cantidad=valor_cant
            )
            self._poblar_tabla(resultados)
        except Exception as e:
            messagebox.showerror("Error al filtrar", str(e))

    def resetear_filtros(self):
        self.entry_filtro_nombre.delete(0, "end")
        self.combo_filtro_tipo.set("Todos")
        self.combo_filtro_cant.set("Todas")
        self.entry_filtro_cant.delete(0, "end")
        self.cargar_ingredientes()

    def _poblar_tabla(self, lista_ingredientes):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for ing in lista_ingredientes:
            self.tree.insert("", "end", values=(
                ing.id, ing.nombre, ing.tipo, ing.cantidad, ing.unidad_medida, f"${ing.costo_unitario:,.2f}"
            ))

    def _obtener_id_valido(self) -> int:
        id_str = self.entry_id.get().strip()
        if not id_str:
            raise ValueError("Debes ingresar un ID válido en el panel derecho.")
        try:
            ingrediente_id = int(id_str)
            if ingrediente_id <= 0:
                raise ValueError()
            return ingrediente_id
        except ValueError:
            raise ValueError("El ID debe ser un número entero positivo.")

    def _validar_campos(self):
        nombre = self.entry_nombre.get().strip().capitalize()
        tipo = self.combo_tipo.get()
        cantidad_str = self.entry_cantidad.get().strip()
        unidad = self.combo_unidad.get()
        costo_str = self.entry_costo.get().strip()
        
        if not nombre or not tipo or not cantidad_str or not unidad or not costo_str:
            raise ValueError("Todos los campos (nombre, tipo, cantidad, unidad y costo) son obligatorios.")
        
        try:
            cantidad = float(cantidad_str)
            costo = float(costo_str)
            if cantidad < 0 or costo < 0:
                raise ValueError("La cantidad y el costo no pueden ser negativos.")
        except ValueError:
            raise ValueError("La cantidad y el costo unitario deben ser números válidos.")
            
        return nombre, tipo, cantidad, unidad, costo

    def _rellenar_campos(self, ing_id, nombre, tipo, cantidad, unidad, costo):
        self.entry_id.delete(0, "end")
        self.entry_id.insert(0, str(ing_id))
        
        self.entry_nombre.delete(0, "end")
        self.entry_nombre.insert(0, nombre)
        
        self.combo_tipo.set(tipo if tipo in TIPOS_INGREDIENTE else TIPOS_INGREDIENTE[0])
        
        self.entry_cantidad.delete(0, "end")
        self.entry_cantidad.insert(0, str(cantidad))
        
        self.combo_unidad.set(unidad if unidad in UNIDADES_MEDIDA else UNIDADES_MEDIDA[0])
        
        self.entry_costo.delete(0, "end")
        self.entry_costo.insert(0, str(costo).replace("$", "").replace(",", ""))

    def buscar_por_id(self):
        try:
            ingrediente_id = self._obtener_id_valido()
            ingrediente = ingrediente_crud.obtener_ingrediente_por_id(ingrediente_id)
            if not ingrediente:
                messagebox.showwarning("No encontrado", f"No existe ningún ingrediente con el ID {ingrediente_id}.")
                return
            self._rellenar_campos(
                ingrediente.id, ingrediente.nombre, ingrediente.tipo, 
                ingrediente.cantidad, ingrediente.unidad_medida, ingrediente.costo_unitario
            )
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def guardar_ingrediente(self):
        try:
            nombre, tipo, cantidad, unidad, costo = self._validar_campos()
            ingrediente_crud.crear_ingrediente(
                nombre=nombre, tipo=tipo, cantidad=cantidad, unidad_medida=unidad, costo_unitario=costo
            )
            messagebox.showinfo("Éxito", "Ingrediente registrado con éxito.")
            self.limpiar_formulario()
            self.cargar_ingredientes()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def actualizar_ingrediente(self):
        try:
            ingrediente_id = self._obtener_id_valido()
            nombre, tipo, cantidad, unidad, costo = self._validar_campos()
            
            ingrediente_crud.actualizar_ingrediente(
                ingrediente_id=ingrediente_id,
                nombre=nombre, tipo=tipo, cantidad=cantidad, unidad_medida=unidad, costo_unitario=costo
            )
            messagebox.showinfo("Éxito", f"Ingrediente ID {ingrediente_id} modificado correctamente.")
            self.limpiar_formulario()
            self.cargar_ingredientes()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def eliminar_ingrediente(self):
        try:
            ingrediente_id = self._obtener_id_valido()
            confirmar = messagebox.askyesno(
                "Confirmar eliminación", 
                f"¿Estás seguro de eliminar el ingrediente con ID {ingrediente_id}?"
            )
            if confirmar:
                ingrediente_crud.eliminar_ingrediente(ingrediente_id)
                messagebox.showinfo("Eliminado", f"Ingrediente ID {ingrediente_id} eliminado del inventario.")
                self.limpiar_formulario()
                self.cargar_ingredientes()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def seleccionar_fila(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        valores = self.tree.item(seleccion[0], "values")
        self._rellenar_campos(valores[0], valores[1], valores[2], valores[3], valores[4], valores[5])

    def limpiar_formulario(self):
        self.entry_id.delete(0, "end")
        self.entry_nombre.delete(0, "end")
        self.combo_tipo.set(TIPOS_INGREDIENTE[0])
        self.entry_cantidad.delete(0, "end")
        self.combo_unidad.set(UNIDADES_MEDIDA[0])
        self.entry_costo.delete(0, "end")
        
        if self.tree.selection():
            self.tree.selection_remove(self.tree.selection())

    def cargar_ingredientes(self):
        try:
            ingredientes = ingrediente_crud.obtener_todos_los_ingredientes()
            self._poblar_tabla(ingredientes)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar el inventario: {e}")