import customtkinter as ctk
from tkinter import messagebox, ttk
from crud import cliente_crud

class ClientesView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  REGISTRO & GESTIÓN DE CLIENTES  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(12, 8))

        # --- Contenedor superior ---
        top_container = ctk.CTkFrame(self, fg_color="transparent")
        top_container.pack(fill="x", padx=40, pady=4)

        # 1. Panel izq: Datos del cliente
        card_registro = ctk.CTkFrame(top_container, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_registro.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        lbl_reg_sub = ctk.CTkLabel(card_registro, text="✧ Datos del Cliente ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_reg_sub.pack(pady=(12, 8))
        
        self.entry_nombre = ctk.CTkEntry(
            card_registro, placeholder_text="  Nombre completo...", width=350, height=34,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_nombre.pack(pady=5, padx=20)
        
        self.entry_email = ctk.CTkEntry(
            card_registro, placeholder_text="  Correo Electrónico (ej. cliente@correo.com)...", width=350, height=34,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_email.pack(pady=5, padx=20)

        btn_left_row = ctk.CTkFrame(card_registro, fg_color="transparent")
        btn_left_row.pack(pady=(12, 16))
        
        btn_guardar = ctk.CTkButton(
            btn_left_row, text="Registrar", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=180, height=35, corner_radius=8,
            command=self.guardar_cliente
        )
        btn_guardar.pack(side="left", padx=(0, 10))

        btn_limpiar = ctk.CTkButton(
            btn_left_row, text="Limpiar", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=155, height=35, corner_radius=8,
            command=self.limpiar_formulario
        )
        btn_limpiar.pack(side="left")

        # 2. Panel der: Acciones
        card_acciones_id = ctk.CTkFrame(top_container, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_acciones_id.pack(side="right", fill="both", padx=(10, 0))

        lbl_id_sub = ctk.CTkLabel(card_acciones_id, text="✧ Acciones ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_id_sub.pack(pady=(12, 8), padx=25)

        id_search_row = ctk.CTkFrame(card_acciones_id, fg_color="transparent")
        id_search_row.pack(pady=5, padx=25)

        self.entry_id = ctk.CTkEntry(
            id_search_row, placeholder_text="ID", 
            width=115, height=34, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", corner_radius=8, justify="center"
        )
        self.entry_id.pack(side="left", padx=(0, 8))

        btn_buscar_id = ctk.CTkButton(
            id_search_row, text="Buscar", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=90, height=34, corner_radius=8,
            command=self.buscar_por_id
        )
        btn_buscar_id.pack(side="left")

        btn_editar = ctk.CTkButton(
            card_acciones_id, text="Modificar", 
            fg_color="#4682B4", hover_color="#5A9BD5", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=213, height=34, corner_radius=8,
            command=self.actualizar_cliente
        )
        btn_editar.pack(pady=6, padx=25)

        btn_eliminar = ctk.CTkButton(
            card_acciones_id, text="Eliminar", 
            fg_color="#B22222", hover_color="#DC143C", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=213, height=34, corner_radius=8,
            command=self.eliminar_cliente
        )
        btn_eliminar.pack(pady=(6, 16), padx=25)

        # --- Tarjeta inf: Filtro y listado de la tabla ---
        card_lista = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_lista.pack(fill="both", expand=True, padx=40, pady=(6, 12))
        
        lbl_lista_sub = ctk.CTkLabel(card_lista, text="✧ Directorio de Clientes ✧", text_color="#D8BFD8", font=("Courier New", 12, "bold"))
        lbl_lista_sub.pack(pady=(8, 4))

        filter_frame = ctk.CTkFrame(card_lista, fg_color="#261844", corner_radius=8)
        filter_frame.pack(fill="x", padx=18, pady=(2, 8))

        self.entry_filtro = ctk.CTkEntry(
            filter_frame, placeholder_text="🔍 Buscar por nombre o correo...", 
            width=320, height=30, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#523B8C", corner_radius=6
        )
        self.entry_filtro.pack(side="left", padx=(12, 8), pady=6, fill="x", expand=True)

        btn_filtrar = ctk.CTkButton(
            filter_frame, text="Filtrar", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=95, height=30, corner_radius=6,
            command=self.aplicar_filtro
        )
        btn_filtrar.pack(side="left", padx=5, pady=6)

        btn_ver_todos = ctk.CTkButton(
            filter_frame, text="Ver Todos", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=100, height=30, corner_radius=6,
            command=self.resetear_filtro
        )
        btn_ver_todos.pack(side="left", padx=(5, 12), pady=6)

        self._configurar_estilo_tabla()

        columnas = ("id", "nombre", "email")
        self.tree = ttk.Treeview(card_lista, columns=columnas, show="headings", height=7, style="Custom.Treeview")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("nombre", text="Nombre del Cliente")
        self.tree.heading("email", text="Correo Electrónico")

        self.tree.column("id", width=60, anchor="center")
        self.tree.column("nombre", width=240, anchor="w")
        self.tree.column("email", width=260, anchor="w")

        self.tree.pack(fill="both", expand=True, padx=18, pady=(2, 12))
        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_fila)
        
        self.cargar_todos_los_clientes()

    def _configurar_estilo_tabla(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Custom.Treeview",
            background="#1A112E",
            foreground="#E6E6FA",
            rowheight=26,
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

    def _obtener_id_valido(self) -> int:
        id_str = self.entry_id.get().strip()
        if not id_str:
            raise ValueError("Debes ingresar un ID válido en el panel derecho.")
        try:
            cliente_id = int(id_str)
            if cliente_id <= 0:
                raise ValueError()
            return cliente_id
        except ValueError:
            raise ValueError("El ID debe ser un número entero positivo.")

    def _rellenar_campos(self, c_id, nombre, email):
        self.entry_id.delete(0, "end")
        self.entry_id.insert(0, str(c_id))
        self.entry_nombre.delete(0, "end")
        self.entry_nombre.insert(0, nombre)
        self.entry_email.delete(0, "end")
        self.entry_email.insert(0, email)

    def guardar_cliente(self):
        nombre = self.entry_nombre.get().strip()
        email = self.entry_email.get().strip()
        
        if not nombre or not email:
            messagebox.showwarning("Validación", "Nombre y correo electrónico son obligatorios.")
            return
        
        try:
            cliente_crud.crear_cliente(nombre=nombre, email=email)
            messagebox.showinfo("Éxito", "Cliente registrado correctamente.")
            self.limpiar_formulario()
            self.cargar_todos_los_clientes()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def buscar_por_id(self):
        try:
            cliente_id = self._obtener_id_valido()
            cliente = cliente_crud.buscar_cliente_por_id(cliente_id)
            if not cliente:
                messagebox.showwarning("No encontrado", f"No se encontró ningún cliente con el ID #{cliente_id}.")
                return
            self._rellenar_campos(cliente.id, cliente.nombre, cliente.email)
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def actualizar_cliente(self):
        try:
            cliente_id = self._obtener_id_valido()
            nombre = self.entry_nombre.get().strip()
            email = self.entry_email.get().strip()

            if not nombre or not email:
                raise ValueError("Nombre y correo electrónico son obligatorios.")

            cliente_crud.actualizar_cliente(cliente_id=cliente_id, nombre=nombre, email=email)
            messagebox.showinfo("Éxito", f"Cliente ID {cliente_id} actualizado correctamente.")
            self.limpiar_formulario()
            self.cargar_todos_los_clientes()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def eliminar_cliente(self):
        try:
            cliente_id = self._obtener_id_valido()
            confirmar = messagebox.askyesno(
                "Confirmar eliminación",
                f"¿Estás seguro de eliminar al cliente con ID {cliente_id}?"
            )
            if confirmar:
                cliente_crud.eliminar_cliente(cliente_id)
                messagebox.showinfo("Eliminado", f"Cliente ID {cliente_id} eliminado del directorio.")
                self.limpiar_formulario()
                self.cargar_todos_los_clientes()
        except ValueError as ve:
            messagebox.showwarning("Validación", str(ve))
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def seleccionar_fila(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        valores = self.tree.item(seleccion[0], "values")
        self._rellenar_campos(valores[0], valores[1], valores[2])

    def aplicar_filtro(self):
        texto = self.entry_filtro.get().strip()
        try:
            resultados = cliente_crud.filtrar_clientes(texto)
            self._poblar_tabla(resultados)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def resetear_filtro(self):
        self.entry_filtro.delete(0, "end")
        self.cargar_todos_los_clientes()

    def limpiar_formulario(self):
        self.entry_id.delete(0, "end")
        self.entry_nombre.delete(0, "end")
        self.entry_email.delete(0, "end")
        if self.tree.selection():
            self.tree.selection_remove(self.tree.selection())

    def _poblar_tabla(self, lista_clientes):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for c in lista_clientes:
            self.tree.insert("", "end", values=(c.id, c.nombre, c.email))

    def cargar_todos_los_clientes(self):
        try:
            clientes = cliente_crud.obtener_clientes()
            self._poblar_tabla(clientes)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los clientes: {e}")