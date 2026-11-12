import customtkinter as ctk
from tkinter import messagebox
from crud import ingrediente_crud

class IngredientesView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  CONTROL DE INGREDIENTES & INVENTARIO  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(15, 10))
        
        card_registro = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_registro.pack(fill="x", padx=40, pady=6)
        
        lbl_reg_sub = ctk.CTkLabel(card_registro, text="✧ Nuevo Ingrediente ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_reg_sub.pack(pady=(10, 6))
        
        self.entry_nombre = ctk.CTkEntry(card_registro, placeholder_text="  Nombre del Ingrediente...", width=400, height=32, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_nombre.pack(pady=4)
        
        self.entry_tipo = ctk.CTkEntry(card_registro, placeholder_text="  Tipo (ej. Verdura, Lácteo)...", width=400, height=32, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_tipo.pack(pady=4)
        
        ing_row = ctk.CTkFrame(card_registro, fg_color="transparent")
        ing_row.pack(pady=4)
        
        self.entry_cantidad = ctk.CTkEntry(ing_row, placeholder_text="  Cantidad...", width=190, height=32, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_cantidad.pack(side="left", padx=5)
        
        self.entry_unidad = ctk.CTkEntry(ing_row, placeholder_text="  Unidad (kg, lt...)", width=200, height=32, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_unidad.pack(side="left", padx=5)
        
        btn_guardar = ctk.CTkButton(
            card_registro, text="Registrar Ingrediente", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=220, height=35, corner_radius=8,
            command=self.guardar_ingrediente
        )
        btn_guardar.pack(pady=(8, 14))

        card_lista = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_lista.pack(fill="x", padx=40, pady=6)
        
        lbl_lista_sub = ctk.CTkLabel(card_lista, text="✧ Inventario Actual ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_lista_sub.pack(pady=(10, 6))
        
        btn_actualizar = ctk.CTkButton(
            card_lista, text="Actualizar Lista", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=160, height=30, corner_radius=8,
            command=self.cargar_ingredientes
        )
        btn_actualizar.pack(pady=4)
        
        self.text_lista = ctk.CTkTextbox(
            card_lista, width=400, height=95,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#523B8C", corner_radius=8
        )
        self.text_lista.pack(pady=(4, 12))
        
        self.cargar_ingredientes()

    def guardar_ingrediente(self):
        try:
            nombre = self.entry_nombre.get().strip()
            tipo = self.entry_tipo.get().strip()
            cantidad_str = self.entry_cantidad.get().strip()
            unidad = self.entry_unidad.get().strip()
            
            if not nombre or not tipo or not cantidad_str or not unidad:
                messagebox.showerror("Error", "Todos los campos son obligatorios.")
                return
            
            cantidad = float(cantidad_str)
            
            ingrediente_crud.crear_ingrediente(nombre=nombre, tipo=tipo, cantidad=cantidad, unidad_medida=unidad)
            messagebox.showinfo("Éxito", "Ingrediente guardado con éxito.")
            
            self.entry_nombre.delete(0, 'end')
            self.entry_tipo.delete(0, 'end')
            self.entry_cantidad.delete(0, 'end')
            self.entry_unidad.delete(0, 'end')
            self.cargar_ingredientes()
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número válido.")
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def cargar_ingredientes(self):
        try:
            ingredientes = ingrediente_crud.obtener_todos_los_ingredientes()
            self.text_lista.delete("1.0", "end")
            
            if not ingredientes:
                self.text_lista.insert("end", "No hay ingredientes en el inventario.")
                return
                
            self.text_lista.insert("end", "ID | Nombre | Tipo | Cant. | Unidad\n")
            self.text_lista.insert("end", "-" * 38 + "\n")
            
            for ing in ingredientes:
                self.text_lista.insert("end", f"{ing.id} | {ing.nombre} | {ing.tipo} | {ing.cantidad} | {ing.unidad_medida}\n")
        except Exception as e:
            self.text_lista.insert("end", f"Error al cargar: {e}")