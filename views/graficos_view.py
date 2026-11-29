import customtkinter as ctk
from graficos import renderizar_grafico

class GraficosView(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)

        lbl_titulo = ctk.CTkLabel(
            self,
            text="✦ ESTADÍSTICAS Y GRÁFICOS ✦",
            font=("Courier New", 18, "bold"),
            text_color="#E6E6FA"
        )
        lbl_titulo.pack(pady=(10, 15))

        frame_control = ctk.CTkFrame(self, fg_color="#23163F", corner_radius=10)
        frame_control.pack(fill="x", padx=15, pady=5)

        lbl_tipo = ctk.CTkLabel(frame_control, text="Tipo de Gráfico:", text_color="#E6E6FA", font=("Courier New", 12, "bold"))
        lbl_tipo.pack(side="left", padx=(15, 5), pady=10)

        self.combo_grafico = ctk.CTkOptionMenu(
            frame_control,
            values=["Ventas por fecha", "Menús más vendidos", "Uso de ingredientes"],
            fg_color="#9370DB",
            button_color="#7B52AB",
            button_hover_color="#BA55D3",
            command=self.al_cambiar_tipo
        )
        self.combo_grafico.pack(side="left", padx=5, pady=10)

        self.lbl_filtro = ctk.CTkLabel(frame_control, text="Periodo:", text_color="#E6E6FA", font=("Courier New", 12, "bold"))
        self.lbl_filtro.pack(side="left", padx=(15, 5), pady=10)

        self.combo_filtro = ctk.CTkOptionMenu(
            frame_control,
            values=["Diario", "Semanal", "Mensual", "Anual"],
            fg_color="#9370DB",
            button_color="#7B52AB",
            button_hover_color="#BA55D3",
            command=self.actualizar_grafico
        )
        self.combo_filtro.pack(side="left", padx=5, pady=10)

        btn_refrescar = ctk.CTkButton(
            frame_control,
            text="↻ Actualizar",
            width=100,
            fg_color="#9370DB",
            hover_color="#BA55D3",
            font=("Courier New", 12, "bold"),
            command=self.actualizar_grafico
        )
        btn_refrescar.pack(side="right", padx=15, pady=10)

        self.frame_grafico = ctk.CTkFrame(self, fg_color="#1A112E", corner_radius=10)
        self.frame_grafico.pack(fill="both", expand=True, padx=15, pady=15)

        self.actualizar_grafico()

    def al_cambiar_tipo(self, choice):
        if choice == "Ventas por fecha":
            self.combo_filtro.configure(state="normal")
        else:
            self.combo_filtro.configure(state="disabled")
        self.actualizar_grafico()

    def actualizar_grafico(self, choice=None):
        tipo = self.combo_grafico.get()
        filtro = self.combo_filtro.get()
        renderizar_grafico(tipo, self.frame_grafico, filtro)