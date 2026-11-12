import customtkinter as ctk

from views import (
    ClientesView,
    IngredientesView,
    MenusView,
    CompraView,
    BoletasView
)

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Sistema de gestion - Programación 2")
        self.geometry("1150x750")
        
        ctk.set_appearance_mode("Dark") 
        
        # Paleta de colores
        self.COLOR_BG = "#1A112E"        # Fondo general muy oscuro
        self.COLOR_SIDEBAR = "#23163F"   # Fondo de la barra lateral
        self.COLOR_PANEL = "#2B1B4E"     # Contenedor de contenido principal
        self.COLOR_ACCENT = "#9370DB"    # Lila brillante para botón activo
        self.COLOR_HOVER = "#BA55D3"     # Hover brillante
        self.COLOR_TEXT = "#E6E6FA"      # Texto lavanda
        
        self.configure(fg_color=self.COLOR_BG)
    
        self.top_bar = ctk.CTkFrame(self, height=40, fg_color="#3D2665", corner_radius=0)
        self.top_bar.pack(side="top", fill="x")
        
        self.lbl_title = ctk.CTkLabel(
            self.top_bar, 
            text="✦ ~ Sistema de Gestión de Pedidos ~ ✦", 
            text_color=self.COLOR_TEXT, 
            font=("Courier New", 13, "bold")
        )
        self.lbl_title.place(relx=0.5, rely=0.5, anchor="center")

        self.main_container = ctk.CTkFrame(self, fg_color=self.COLOR_BG, corner_radius=0)
        self.main_container.pack(fill="both", expand=True, padx=10, pady=10)

        self.sidebar_frame = ctk.CTkFrame(self.main_container, width=220, fg_color=self.COLOR_SIDEBAR, corner_radius=10)
        self.sidebar_frame.pack(side="left", fill="y", padx=(0, 10), pady=5)
        
        lbl_menu = ctk.CTkLabel(self.sidebar_frame, text="✦ NAVEGACIÓN ✦", text_color="#D8BFD8", font=("Courier New", 14, "bold"))
        lbl_menu.pack(pady=(20, 15))

        self.content_frame = ctk.CTkFrame(self.main_container, fg_color=self.COLOR_PANEL, corner_radius=10)
        self.content_frame.pack(side="right", fill="both", expand=True, pady=5)

        self.views = {}
        self.current_view = None

        self.views["Clientes"] = ClientesView(master=self.content_frame)
        self.views["Ingredientes"] = IngredientesView(master=self.content_frame)
        self.views["Gestión de Menús"] = MenusView(master=self.content_frame)
        self.views["Panel de Compra"] = CompraView(master=self.content_frame)
        self.views["Boletas y Pedidos"] = BoletasView(master=self.content_frame)

        self.nav_buttons = {}

        menu_items = ["Clientes", "Ingredientes", "Gestión de Menús", "Panel de Compra", "Boletas y Pedidos"]
        for item in menu_items:
            btn = ctk.CTkButton(
                self.sidebar_frame,
                text=f"› {item}",
                font=("Courier New", 12, "bold"),
                fg_color="transparent",
                text_color=self.COLOR_TEXT,
                hover_color="#3D2665",
                anchor="w",
                height=40,
                command=lambda name=item: self.show_view(name)
            )
            btn.pack(fill="x", padx=10, pady=5)
            self.nav_buttons[item] = btn

        self.show_view("Clientes")

    def show_view(self, view_name):
        if self.current_view:
            self.current_view.pack_forget()

        for name, btn in self.nav_buttons.items():
            if name == view_name:
                btn.configure(fg_color=self.COLOR_ACCENT, text_color="#FFFFFF")
            else:
                btn.configure(fg_color="transparent", text_color=self.COLOR_TEXT)

        view = self.views[view_name]
        view.pack(fill="both", expand=True, padx=10, pady=10)
        self.current_view = view

if __name__ == "__main__":
    app = MainApp()
    app.mainloop()