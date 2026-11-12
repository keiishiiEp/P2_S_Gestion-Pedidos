import customtkinter as ctk
from tkinter import messagebox
from crud import menu_crud, ingrediente_crud

class MenusView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        self.ingredientes_temp = []
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="-- GESTIÓN AVANZADA DE MENÚS --", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(15, 10))
        
        card_registro = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_registro.pack(fill="x", padx=40, pady=6)
        
        lbl_reg_sub = ctk.CTkLabel(card_registro, text="✧ Nuevo Menú & Receta ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_reg_sub.pack(pady=(10, 6))
        
        self.entry_nombre = ctk.CTkEntry(card_registro, placeholder_text="  Nombre del Menú...", width=400, height=32, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_nombre.pack(pady=4)
        
        self.entry_desc = ctk.CTkEntry(card_registro, placeholder_text="  Descripción del Menú...", width=400, height=32, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_desc.pack(pady=4)
        
        lbl_ing_sec = ctk.CTkLabel(card_registro, text="─── Agregar Ingredientes a la Receta ───", text_color="#B19CD9", font=("Courier New", 11, "italic"))
        lbl_ing_sec.pack(pady=(8, 4))
        
        ing_row = ctk.CTkFrame(card_registro, fg_color="transparent")
        ing_row.pack(pady=4)
        
        self.diccionario_ingredientes = self.obtener_opciones_ingredientes()
        opciones_combo = list(self.diccionario_ingredientes.values()) if self.diccionario_ingredientes else ["No hay ingredientes"]
        
        self.combo_ingredientes = ctk.CTkComboBox(
            ing_row, values=opciones_combo, width=240, height=32,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", button_color="#9370DB", button_hover_color="#BA55D3"
        )
        self.combo_ingredientes.pack(side="left", padx=5)
        if opciones_combo:
            self.combo_ingredientes.set(opciones_combo[0])
            
        self.entry_ing_cant = ctk.CTkEntry(ing_row, placeholder_text=" Cantidad", width=150, height=32, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_ing_cant.pack(side="left", padx=5)
        
        btn_agregar_ing = ctk.CTkButton(
            card_registro, text="+ Agregar a la Receta", 
            fg_color="#6A5ACD", hover_color="#8A2BE2", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=200, height=28, corner_radius=8,
            command=self.agregar_ingrediente_temp
        )
        btn_agregar_ing.pack(pady=6)
        
        self.text_preview = ctk.CTkTextbox(
            card_registro, width=400, height=65,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#523B8C", corner_radius=8
        )
        self.text_preview.pack(pady=4)
        self.text_preview.insert("end", "Ingredientes añadidos: Ninguno aún.")
        
        btn_guardar_menu = ctk.CTkButton(
            card_registro, text="Guardar Menú Completo", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=220, height=35, corner_radius=8,
            command=self.guardar_menu_completo
        )
        btn_guardar_menu.pack(pady=(8, 14))

        card_lista = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_lista.pack(fill="both", expand=True,padx=40, pady=10)
        
        lbl_lista_sub = ctk.CTkLabel(card_lista, text="✧ Menús Registrados ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_lista_sub.pack(pady=(10, 6))
        
        btn_actualizar = ctk.CTkButton(
            card_lista, text="Actualizar Lista", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=160, height=30, corner_radius=8,
            command=self.cargar_menus
        )
        btn_actualizar.pack(pady=4)
        
        self.text_menus = ctk.CTkTextbox(
            card_lista,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#523B8C", corner_radius=8
        )
        self.text_menus.pack(fill="both", expand=True, padx=15,pady=(8, 15))
        
        self.cargar_menus()

    def obtener_opciones_ingredientes(self):
        try:
            ingredientes = ingrediente_crud.obtener_todos_los_ingredientes()
            mapeo = {}
            for ing in ingredientes:
                texto = f"[{ing.id}] {ing.nombre} ({ing.unidad_medida})"
                mapeo[ing.id] = texto
            return mapeo
        except Exception:
            return {}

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
            ing_id = int(seleccion_combo.split("]")[0].replace("[", ""))
            ing_nombre = seleccion_combo.split("]")[1].split("(")[0].strip()
            
            for item in self.ingredientes_temp:
                if item["ingrediente_id"] == ing_id:
                    item["cantidad_requerida"] = cantidad
                    self.actualizar_preview()
                    self.entry_ing_cant.delete(0, 'end')
                    return
            
            self.ingredientes_temp.append({
                "ingrediente_id": ing_id,
                "nombre": ing_nombre,
                "cantidad_requerida": cantidad
            })
            
            self.actualizar_preview()
            self.entry_ing_cant.delete(0, 'end')
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número válido.")

    def actualizar_preview(self):
        self.text_preview.delete("1.0", "end")
        if not self.ingredientes_temp:
            self.text_preview.insert("end", "Ingredientes añadidos: Ninguno aún.")
            return
            
        resumen = "Receta actual:\n"
        for item in self.ingredientes_temp:
            resumen += f"• {item['nombre']} (Cant: {item['cantidad_requerida']})\n"
        self.text_preview.insert("end", resumen)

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
            self.entry_nombre.delete(0, 'end')
            self.entry_desc.delete(0, 'end')
            self.ingredientes_temp.clear()
            self.actualizar_preview()
            self.cargar_menus()
        except Exception as e:
            messagebox.showerror("Error de Base de Datos", str(e))

    def cargar_menus(self):
        try:
            menus = menu_crud.obtener_todos_los_menus()
            self.text_menus.delete("1.0", "end")
            
            if not menus:
                self.text_menus.insert("end", "No hay menús registrados.")
                return
                
            self.text_menus.insert("end", "ID | Nombre | Descripción | Ingredientes\n")
            self.text_menus.insert("end", "-" * 45 + "\n")
            
            for m in menus:
                ingredientes_nombres = [ing.nombre for ing in m.ingredientes] if hasattr(m, "ingredientes") else []
                ing_formateados = ", ".join(ingredientes_nombres) if ingredientes_nombres else "Sin ingredientes"
                
                linea = f"#{m.id} | {m.nombre} | {m.descripcion} | [{ing_formateados}]\n"
                self.text_menus.insert("end", linea)
        except Exception as e:
            self.text_menus.delete("1.0", "end")
            self.text_menus.insert("end", f"Error al cargar: {str(e)}")