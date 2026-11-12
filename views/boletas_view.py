import customtkinter as ctk
from tkinter import messagebox
from crud import pedido_crud

class BoletasView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  HISTORIAL DE BOLETAS & PEDIDOS  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(15, 10))
        
        card_historial = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_historial.pack(fill="x", padx=40, pady=10)
        
        lbl_sub = ctk.CTkLabel(card_historial, text="✧ Registro de Transacciones ✧", text_color="#D8BFD8", font=("Courier New", 13, "bold"))
        lbl_sub.pack(pady=(10, 6))
        
        btn_refrescar = ctk.CTkButton(
            card_historial, text="Actualizar Historial", 
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 12, "bold"), width=160, height=30, corner_radius=8,
            command=self.cargar_boletas
        )
        btn_refrescar.pack(pady=4)
        
        self.text_boletas = ctk.CTkTextbox(
            card_historial, width=390, height=180,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#523B8C", corner_radius=8
        )
        self.text_boletas.pack(pady=(6, 12))
        
        self.cargar_boletas()

    def cargar_boletas(self):
        try:
            pedidos = pedido_crud.obtener_todos_los_pedidos()
            self.text_boletas.delete("1.0", "end")
            
            if not pedidos:
                self.text_boletas.insert("end", "No hay boletas o pedidos registrados todavía.")
                return
                
            self.text_boletas.insert("end", "ID | Cli. | Cant. | Total | Fecha / Detalle\n")
            self.text_boletas.insert("end", "-" * 42 + "\n")
            
            for p in pedidos:
                linea = f"#{p.id} | C:{p.cliente_id} | Q:{p.cantidad_menus} | ${p.total} | {p.fecha_creacion}\n"
                self.text_boletas.insert("end", linea)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar el historial: {e}")