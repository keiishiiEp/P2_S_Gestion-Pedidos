import customtkinter as ctk
from tkinter import messagebox
from crud import cliente_crud

class ClientesView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  REGISTRO & GESTIÓN DE CLIENTES  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 20, "bold")
        )
        lbl_title.pack(pady=(15, 10))

        card_registro = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_registro.pack(fill="x", padx=40, pady=8)
        
        lbl_reg_sub = ctk.CTkLabel(card_registro, text="✧ Nuevo Cliente ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_reg_sub.pack(pady=(8, 4))
        
        self.entry_nombre = ctk.CTkEntry(
            card_registro, placeholder_text="  Nombre del Cliente...", width=380, height=30,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_nombre.pack(pady=4)
        
        self.entry_email = ctk.CTkEntry(
            card_registro, placeholder_text="  Correo Electrónico...", width=380, height=30,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_email.pack(pady=4)
        
        btn_guardar = ctk.CTkButton(
            card_registro, text="Guardar Cliente", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=160, height=30, corner_radius=8,
            command=self.guardar_cliente
        )
        btn_guardar.pack(pady=(6, 10))

        card_consultas = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_consultas.pack(fill="x", padx=40, pady=8)
        
        lbl_cons_sub = ctk.CTkLabel(card_consultas, text="✧ Panel de Consultas y Reportes ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_cons_sub.pack(pady=(8, 4))
        
        action_row = ctk.CTkFrame(card_consultas, fg_color="transparent")
        action_row.pack(pady=4)
        
        self.entry_buscar_id = ctk.CTkEntry(
            action_row, placeholder_text="  ID...", width=180, height=30,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8
        )
        self.entry_buscar_id.pack(side="left", padx=4)
        
        btn_buscar_id = ctk.CTkButton(
            action_row, text="Buscar ID", 
            fg_color="#6A5ACD", hover_color="#8A2BE2", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=100, height=30, corner_radius=8,
            command=self.ejecutar_busqueda_id
        )
        btn_buscar_id.pack(side="left", padx=4)
        
        btn_ver_todos = ctk.CTkButton(
            action_row, text="Ver Todos", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=100, height=30, corner_radius=8,
            command=self.cargar_todos_los_clientes
        )
        btn_ver_todos.pack(side="left", padx=4)
        
        self.text_resultados = ctk.CTkTextbox(
            card_consultas, width=390, height=110,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#523B8C", corner_radius=8
        )
        self.text_resultados.pack(pady=(6, 10))
        
        self.cargar_todos_los_clientes()

    def guardar_cliente(self):
        nombre = self.entry_nombre.get().strip()
        email = self.entry_email.get().strip()
        
        if not nombre or not email:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        try:
            cliente_crud.crear_cliente(nombre=nombre, email=email)
            messagebox.showinfo("Éxito", "Cliente registrado correctamente")
            self.entry_nombre.delete(0, 'end')
            self.entry_email.delete(0, 'end')
            self.cargar_todos_los_clientes()
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def ejecutar_busqueda_id(self):
        cliente_id_str = self.entry_buscar_id.get().strip()
        if not cliente_id_str.isdigit():
            messagebox.showerror("Error", "El ID debe ser un número válido.")
            return
        
        try:
            cliente = cliente_crud.buscar_cliente_por_id(int(cliente_id_str))
            self.text_resultados.delete("1.0", "end")
            if cliente:
                resultado = f"✦ CLIENTE ENCONTRADO ✦\n- ID: {cliente.id}\n- Nombre: {cliente.nombre}\n- Correo: {cliente.email}"
                self.text_resultados.insert("end", resultado)
            else:
                self.text_resultados.insert("end", f"No se encontró ningún cliente con el ID #{cliente_id_str}.")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")

    def cargar_todos_los_clientes(self):
        try:
            clientes = cliente_crud.obtener_clientes()
            self.text_resultados.delete("1.0", "end")
            
            if not clientes:
                self.text_resultados.insert("end", "No hay clientes registrados.")
                return
            
            self.text_resultados.insert("end", "ID | Nombre del Cliente | Correo\n")
            self.text_resultados.insert("end", "-" * 42 + "\n")
            
            for c in clientes:
                self.text_resultados.insert("end", f"{c.id} | {c.nombre} | {c.email}\n")
        except Exception as e:
            self.text_resultados.insert("end", f"Error al cargar: {e}")