import customtkinter as ctk
from tkinter import messagebox, ttk
from crud import menu_crud, ingrediente_crud

class MenusView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        self.ingredientes_temp = []
        
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  GESTIÓN DE MENÚS & RECETAS  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(12, 8))

        # --- Contenedor sup ---
        top_container = ctk.CTkFrame(self, fg_color="transparent")
        top_container.pack(fill="x", padx=40, pady=4)

        # 1. Panel izq: Acciones por id
        card_registro = ctk.CTkFrame(
            top_container, fg_color="#34225C", corner_radius=12,
            border_width=1, border_color="#523B8C"
        )
        card_registro.pack(side="left", fill="both", expand=True, padx=(0, 10))

        lbl_reg_sub = ctk.CTkLabel(
            card_registro, text="✧ Datos del Menú & Receta ✧",
            text_color="#D8BFD8", font=("Courier New", 13, "bold")
        )
        lbl_reg_sub.pack(pady=(10, 6))

        info_row = ctk.CTkFrame(card_registro, fg_color="transparent")
        info_row.pack(fill="x", padx=20, pady=4)

        self.entry_nombre = ctk.CTkEntry(
            info_row, placeholder_text="Nombre del Menú...",
            width=210, height=32, fg_color="#1A112E",
            text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_nombre.pack(side="left", padx=(0, 8), fill="x", expand=True)

        self.entry_desc = ctk.CTkEntry(
            info_row, placeholder_text="Descripción...",
            width=230, height=32, fg_color="#1A112E",
            text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_desc.pack(side="left", fill="x", expand=True)

        columnas_receta = ctk.CTkFrame(card_registro, fg_color="transparent")
        columnas_receta.pack(fill="x", padx=20, pady=(6, 4))
        columnas_receta.grid_columnconfigure(0, weight=1, uniform="receta")
        columnas_receta.grid_columnconfigure(1, weight=1, uniform="receta")

        # Sub-columna Izquierda: Selector de Ingredientes
        col_izq = ctk.CTkFrame(
            columnas_receta, fg_color="#2B1B4E", corner_radius=10,
            border_width=1, border_color="#523B8C"
        )
        col_izq.grid(row=0, column=0, sticky="nsew", padx=(0, 6), pady=2)

        lbl_izq = ctk.CTkLabel(
            col_izq, text="↓ Agregar Ingrediente ↓",
            text_color="#B19CD9", font=("Courier New", 11, "bold")
        )
        lbl_izq.pack(pady=(6, 4))

        self.diccionario_ingredientes = self.obtener_opciones_ingredientes()
        opciones_combo = (
            list(self.diccionario_ingredientes.values())
            if self.diccionario_ingredientes
            else ["No hay ingredientes"]
        )

        self.combo_ingredientes = ctk.CTkComboBox(
            col_izq, values=opciones_combo, width=210, height=28,
            fg_color="#1A112E", text_color="#E6E6FA",
            border_color="#9370DB", button_color="#9370DB",
            button_hover_color="#BA55D3"
        )
        self.combo_ingredientes.pack(pady=3, padx=10)
        if opciones_combo:
            self.combo_ingredientes.set(opciones_combo[0])

        self.entry_ing_cant = ctk.CTkEntry(
            col_izq, placeholder_text="Cantidad requerida...",
            width=210, height=28, fg_color="#1A112E",
            text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_ing_cant.pack(pady=3, padx=10)

        self.combo_ingredientes.bind("<Button-1>", lambda _: self.refrescar_combos_ingredientes())
        
        receta_btns = ctk.CTkFrame(col_izq, fg_color="transparent")
        receta_btns.pack(pady=(4, 8))

        btn_agregar_ing = ctk.CTkButton(
            receta_btns, text="+ Añadir",
            fg_color="#6A5ACD", hover_color="#8A2BE2", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=95, height=28, corner_radius=6,
            command=self.agregar_ingrediente_temp
        )
        btn_agregar_ing.pack(side="left", padx=3)

        btn_quitar_ing = ctk.CTkButton(
            receta_btns, text="- Quitar",
            fg_color="#8B3A62", hover_color="#B03060", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=95, height=28, corner_radius=6,
            command=self.quitar_ingrediente_temp
        )
        btn_quitar_ing.pack(side="left", padx=3)

        # Sub-columna Derecha: Vista previa de la Receta
        col_der = ctk.CTkFrame(
            columnas_receta, fg_color="#2B1B4E", corner_radius=10,
            border_width=1, border_color="#523B8C"
        )
        col_der.grid(row=0, column=1, sticky="nsew", padx=(6, 0), pady=2)

        lbl_der = ctk.CTkLabel(
            col_der, text="✧ Receta Actual ✧",
            text_color="#D8BFD8", font=("Courier New", 11, "bold")
        )
        lbl_der.pack(pady=(6, 4))

        self.text_preview = ctk.CTkTextbox(
            col_der, height=95, fg_color="#1A112E",
            text_color="#E6E6FA", border_color="#523B8C", corner_radius=8,
            font=("Courier New", 11)
        )
        self.text_preview.pack(fill="both", expand=True, padx=10, pady=(2, 8))
        self.text_preview.insert("end", "Sin ingredientes aún.")

        btn_left_row = ctk.CTkFrame(card_registro, fg_color="transparent")
        btn_left_row.pack(pady=(6, 12))

        btn_guardar_menu = ctk.CTkButton(
            btn_left_row, text="Registrar Menú",
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=180, height=34, corner_radius=8,
            command=self.guardar_menu_completo
        )
        btn_guardar_menu.pack(side="left", padx=(0, 10))

        btn_limpiar = ctk.CTkButton(
            btn_left_row, text="Limpiar",
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=140, height=34, corner_radius=8,
            command=self.limpiar_formulario
        )
        btn_limpiar.pack(side="left")

        # 2. Panel der: Acciones
        card_acciones_id = ctk.CTkFrame(
            top_container, fg_color="#34225C", corner_radius=12,
            border_width=1, border_color="#523B8C"
        )
        card_acciones_id.pack(side="right", fill="both", padx=(10, 0))

        lbl_id_sub = ctk.CTkLabel(
            card_acciones_id, text="✧ Acciones ✧",
            text_color="#D8BFD8", font=("Courier New", 13, "bold")
        )
        lbl_id_sub.pack(pady=(12, 8), padx=22)

        id_search_row = ctk.CTkFrame(card_acciones_id, fg_color="transparent")
        id_search_row.pack(pady=6, padx=22)

        self.entry_id = ctk.CTkEntry(
            id_search_row, placeholder_text="ID...",
            width=110, height=34, fg_color="#1A112E", text_color="#E6E6FA",
            border_color="#9370DB", corner_radius=8, justify="center"
        )
        self.entry_id.pack(side="left", padx=(0, 8))

        btn_buscar_id = ctk.CTkButton(
            id_search_row, text="Buscar",
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=85, height=34, corner_radius=8,
            command=self.buscar_por_id
        )
        btn_buscar_id.pack(side="left")

        btn_editar = ctk.CTkButton(
            card_acciones_id, text="Modificar",
            fg_color="#4682B4", hover_color="#5A9BD5", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=203, height=36, corner_radius=8,
            command=self.actualizar_menu
        )
        btn_editar.pack(pady=8, padx=22)

        btn_eliminar = ctk.CTkButton(
            card_acciones_id, text="Eliminar",
            fg_color="#B22222", hover_color="#DC143C", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=203, height=36, corner_radius=8,
            command=self.eliminar_menu
        )
        btn_eliminar.pack(pady=(6, 14), padx=22)

        # --- Tarjeta inf: Filtros y listado ---
        card_lista = ctk.CTkFrame(
            self, fg_color="#34225C", corner_radius=12,
            border_width=1, border_color="#523B8C"
        )
        card_lista.pack(fill="both", expand=True, padx=40, pady=(6, 12))
        
        lbl_lista_sub = ctk.CTkLabel(
            card_lista, text="✧ Menús Registrados & Filtros ✧",
            text_color="#D8BFD8", font=("Courier New", 12, "bold")
        )
        lbl_lista_sub.pack(pady=(8, 4))

        filter_frame = ctk.CTkFrame(card_lista, fg_color="#261844", corner_radius=8)
        filter_frame.pack(fill="x", padx=18, pady=(2, 8))

        self.entry_filtro_nombre = ctk.CTkEntry(
            filter_frame, placeholder_text="🔍 Nombre del menú...",
            width=200, height=30, fg_color="#1A112E", text_color="#E6E6FA",
            border_color="#523B8C", corner_radius=6
        )
        self.entry_filtro_nombre.pack(side="left", padx=(10, 8), pady=6)

        opciones_filtro_ing = ["Todos los ingredientes"] + opciones_combo if self.diccionario_ingredientes else ["Todos los ingredientes"]
        self.combo_filtro_ing = ctk.CTkOptionMenu(
            filter_frame, values=opciones_filtro_ing,
            width=220, height=30, fg_color="#1A112E", button_color="#4E3380",
            button_hover_color="#6A5ACD", text_color="#E6E6FA", corner_radius=6
        )
        self.combo_filtro_ing.set("Todos los ingredientes")
        self.combo_filtro_ing.pack(side="left", padx=8, pady=6)

        btn_filtrar = ctk.CTkButton(
            filter_frame, text="Filtrar",
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=90, height=30, corner_radius=6,
            command=self.aplicar_filtros
        )
        btn_filtrar.pack(side="left", padx=(8, 5), pady=6)

        btn_reset_filtro = ctk.CTkButton(
            filter_frame, text="Ver Todos",
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=95, height=30, corner_radius=6,
            command=self.resetear_filtros
        )
        btn_reset_filtro.pack(side="left", padx=(5, 10), pady=6)

        self._configurar_estilo_tabla()

        columnas = ("id", "nombre", "descripcion", "receta")
        self.tree = ttk.Treeview(card_lista, columns=columnas, show="headings", height=6, style="Custom.Treeview")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("nombre", text="Nombre del Menú")
        self.tree.heading("descripcion", text="Descripción")
        self.tree.heading("receta", text="Ingredientes y Cantidades")

        self.tree.column("id", width=45, anchor="center")
        self.tree.column("nombre", width=160, anchor="w")
        self.tree.column("descripcion", width=180, anchor="w")
        self.tree.column("receta", width=320, anchor="w")

        self.tree.pack(fill="both", expand=True, padx=18, pady=(2, 12))
        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_fila)
        
        self.cargar_menus()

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

    def obtener_opciones_ingredientes(self):
        try:
            ingredientes = ingrediente_crud.obtener_todos_los_ingredientes()
            return {ing.id: f"[{ing.id}] {ing.nombre} ({ing.unidad_medida})" for ing in ingredientes}
        except Exception:
            return {}

    def refrescar_combos_ingredientes(self):
        seleccion_actual = self.combo_ingredientes.get()
        self.diccionario_ingredientes = self.obtener_opciones_ingredientes()
        opciones = list(self.diccionario_ingredientes.values()) if self.diccionario_ingredientes else ["No hay ingredientes"]
        
        self.combo_ingredientes.configure(values=opciones)
        self.combo_filtro_ing.configure(values=["Todos los ingredientes"] + (opciones if self.diccionario_ingredientes else []))

        if seleccion_actual == "No hay ingredientes" or seleccion_actual not in opciones:
            self.combo_ingredientes.set(opciones[0])

    def agregar_ingrediente_temp(self):
        seleccion_combo = self.combo_ingredientes.get()
        cantidad_str = self.entry_ing_cant.get().strip()
        
        if not seleccion_combo or "No hay" in seleccion_combo:
            messagebox.showerror("Error", "Debe registrar ingredientes primero.")
            return
        if not cantidad_str:
            messagebox.showerror("Error", "Debe ingresar la cantidad requerida.")
            return
            
        try:
            cantidad = float(cantidad_str)
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor a 0.")
                return

            ing_id = int(seleccion_combo.split("]")[0].replace("[", ""))
            ing_nombre = seleccion_combo.split("]")[1].split("(")[0].strip()
            unidad = seleccion_combo.split("(")[1].replace(")", "").strip()
            
            for item in self.ingredientes_temp:
                if item["ingrediente_id"] == ing_id:
                    item["cantidad_requerida"] = cantidad
                    self.actualizar_preview()
                    self.entry_ing_cant.delete(0, 'end')
                    return
            
            self.ingredientes_temp.append({
                "ingrediente_id": ing_id,
                "nombre": ing_nombre,
                "unidad_medida": unidad,
                "cantidad_requerida": cantidad
            })
            
            self.actualizar_preview()
            self.entry_ing_cant.delete(0, 'end')
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número válido.")

    def quitar_ingrediente_temp(self):
        seleccion_combo = self.combo_ingredientes.get()
        if not seleccion_combo or "No hay" in seleccion_combo:
            return
        try:
            ing_id = int(seleccion_combo.split("]")[0].replace("[", ""))
            self.ingredientes_temp = [i for i in self.ingredientes_temp if i["ingrediente_id"] != ing_id]
            self.actualizar_preview()
        except Exception:
            pass

    def actualizar_preview(self):
        self.text_preview.delete("1.0", "end")
        if not self.ingredientes_temp:
            self.text_preview.insert("end", "Sin ingredientes aún.")
            return
            
        resumen = ""
        for item in self.ingredientes_temp:
            unidad = item.get("unidad_medida", "")
            resumen += f"• {item['nombre']}: {item['cantidad_requerida']} {unidad}\n"
        self.text_preview.insert("end", resumen.strip())

    def _obtener_id_valido(self) -> int:
        id_str = self.entry_id.get().strip()
        if not id_str:
            raise ValueError("Debes ingresar un ID de menú en el panel derecho.")
        try:
            menu_id = int(id_str)
            if menu_id <= 0:
                raise ValueError()
            return menu_id
        except ValueError:
            raise ValueError("El ID debe ser un número entero positivo.")

    def _cargar_datos_en_formulario(self, menu_dict):
        self.entry_id.delete(0, "end")
        self.entry_id.insert(0, str(menu_dict["id"]))

        self.entry_nombre.delete(0, "end")
        self.entry_nombre.insert(0, menu_dict["nombre"])

        self.entry_desc.delete(0, "end")
        self.entry_desc.insert(0, menu_dict["descripcion"])

        self.ingredientes_temp = [
            {
                "ingrediente_id": ing["ingrediente_id"],
                "nombre": ing["nombre"],
                "unidad_medida": ing["unidad_medida"],
                "cantidad_requerida": ing["cantidad_requerida"]
            }
            for ing in menu_dict["ingredientes"]
        ]
        self.actualizar_preview()

    def buscar_por_id(self):
        try:
            menu_id = self._obtener_id_valido()
            menu = menu_crud.obtener_menu_por_id(menu_id)
            if not menu:
                messagebox.showwarning("No encontrado", f"No existe ningún menú con el ID {menu_id}.")
                return
            self._cargar_datos_en_formulario(menu)
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def guardar_menu_completo(self):
        nombre = self.entry_nombre.get().strip()
        descripcion = self.entry_desc.get().strip()
        
        if not nombre:
            messagebox.showerror("Error", "El nombre del menú es obligatorio.")
            return
        if not self.ingredientes_temp:
            messagebox.showwarning("Advertencia", "Debe agregar al menos un ingrediente a la receta.")
            return
            
        try:
            menu_crud.crear_menu_con_ingredientes(
                nombre=nombre,
                descripcion=descripcion,
                ingredientes_data=self.ingredientes_temp
            )
            messagebox.showinfo("Éxito", "¡Menú y receta creados correctamente!")
            self.limpiar_formulario()
            self.cargar_menus()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def actualizar_menu(self):
        try:
            menu_id = self._obtener_id_valido()
            nombre = self.entry_nombre.get().strip()
            descripcion = self.entry_desc.get().strip()

            if not nombre:
                raise ValueError("El nombre del menú es obligatorio.")
            if not self.ingredientes_temp:
                raise ValueError("La receta debe tener al menos un ingrediente.")

            menu_crud.actualizar_menu(
                menu_id=menu_id,
                nombre=nombre,
                descripcion=descripcion,
                ingredientes_data=self.ingredientes_temp
            )
            messagebox.showinfo("Éxito", f"Menú ID {menu_id} actualizado correctamente.")
            self.limpiar_formulario()
            self.cargar_menus()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def eliminar_menu(self):
        try:
            menu_id = self._obtener_id_valido()
            confirmar = messagebox.askyesno(
                "Confirmar eliminación",
                f"¿Estás seguro de eliminar el menú con ID {menu_id}?"
            )
            if confirmar:
                menu_crud.eliminar_menu(menu_id)
                messagebox.showinfo("Eliminado", f"Menú ID {menu_id} eliminado correctamente.")
                self.limpiar_formulario()
                self.cargar_menus()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def seleccionar_fila(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        valores = self.tree.item(seleccion[0], "values")
        menu_id = int(valores[0])
        menu = menu_crud.obtener_menu_por_id(menu_id)
        if menu:
            self._cargar_datos_en_formulario(menu)

    def aplicar_filtros(self):
        try:
            nombre = self.entry_filtro_nombre.get().strip()
            seleccion_ing = self.combo_filtro_ing.get()
            ing_id = None
            if seleccion_ing and seleccion_ing != "Todos los ingredientes" and "[" in seleccion_ing:
                ing_id = int(seleccion_ing.split("]")[0].replace("[", ""))

            resultados = menu_crud.filtrar_menus(nombre_menu=nombre, ingrediente_id=ing_id)
            self._poblar_tabla(resultados)
        except Exception as e:
            messagebox.showerror("Error al filtrar", str(e))

    def resetear_filtros(self):
        self.entry_filtro_nombre.delete(0, "end")
        self.combo_filtro_ing.set("Todos los ingredientes")
        self.refrescar_combos_ingredientes()
        self.cargar_menus()

    def limpiar_formulario(self):
        self.entry_id.delete(0, "end")
        self.entry_nombre.delete(0, "end")
        self.entry_desc.delete(0, "end")
        self.entry_ing_cant.delete(0, "end")
        self.ingredientes_temp.clear()
        self.actualizar_preview()
        if self.tree.selection():
            self.tree.selection_remove(self.tree.selection())

    def _poblar_tabla(self, lista_menus):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for m in lista_menus:
            receta_txt = ", ".join(
                [f"{i['nombre']} ({i['cantidad_requerida']} {i['unidad_medida']})" for i in m["ingredientes"]]
            ) or "Sin ingredientes"
            self.tree.insert("", "end", values=(m["id"], m["nombre"], m["descripcion"], receta_txt))

    def cargar_menus(self):
        try:
            self.refrescar_combos_ingredientes()
            menus = menu_crud.obtener_todos_los_menus()
            self._poblar_tabla(menus)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los menús: {e}")