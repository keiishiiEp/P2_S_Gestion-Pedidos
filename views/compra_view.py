import customtkinter as ctk
from tkinter import messagebox
from crud import cliente_crud, pedido_crud

class CompraView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  PANEL DE COMPRA & SIMULACIÓN  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(20, 10))
        
        card_compra = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_compra.pack(fill="x", padx=40, pady=10)
        
        lbl_sub = ctk.CTkLabel(card_compra, text="✧ Generar Nuevo Pedido / Boleta ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_sub.pack(pady=(12, 8))
        
        self.entry_cliente_id = ctk.CTkEntry(card_compra, placeholder_text="  ID del Cliente...", width=380, height=35, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_cliente_id.pack(pady=6)
        
        self.entry_menus_cant = ctk.CTkEntry(card_compra, placeholder_text="  Cantidad de Menús...", width=380, height=35, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_menus_cant.pack(pady=6)
        
        self.entry_total = ctk.CTkEntry(card_compra, placeholder_text="  Total a Pagar ($)...", width=380, height=35, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB", corner_radius=8)
        self.entry_total.pack(pady=6)
        
        btn_procesar = ctk.CTkButton(
            card_compra, text="Simular Compra y Generar Boleta", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=220, height=35, corner_radius=8,
            command=self.procesar_compra
        )
        btn_procesar.pack(pady=(10, 15))

    def procesar_compra(self):
        try:
            cliente_id = int(self.entry_cliente_id.get().strip())
            cantidad_menus = int(self.entry_menus_cant.get().strip())
            total = float(self.entry_total.get().strip())
            
            cliente = cliente_crud.buscar_cliente_por_id(cliente_id)
            if not cliente:
                messagebox.showwarning("Advertencia", "El ID de cliente ingresado no existe.")
                return
            
            pedido_crud.registrar_pedido(
                cliente_id=cliente_id,
                cantidad_menus=cantidad_menus,
                total=total,
                descripcion=f"Compra simulada de {cantidad_menus} menús"
            )
            
            messagebox.showinfo("Éxito", "¡Compra procesada y boleta generada en la BD!")
            self.entry_cliente_id.delete(0, 'end')
            self.entry_menus_cant.delete(0, 'end')
            self.entry_total.delete(0, 'end')
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos.")
        except Exception as e:
            messagebox.showerror("Error", str(e))