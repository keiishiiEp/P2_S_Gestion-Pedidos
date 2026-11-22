import customtkinter as ctk
from tkinter import messagebox, ttk
from crud import pedido_crud, cliente_crud
from services import boleta_service

class BoletasView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        self.boleta_seleccionada_id = None
        self.texto_boleta_actual = ""

        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  HISTORIAL DE BOLETAS & PEDIDOS EMITIDOS  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(15, 10))

        # --- Contenedor principal ---
        main_container = ctk.CTkFrame(self, fg_color="transparent")
        main_container.pack(fill="both", expand=True, padx=35, pady=(4, 15))
        main_container.grid_columnconfigure(0, weight=3)
        main_container.grid_columnconfigure(1, weight=2)
        main_container.grid_rowconfigure(0, weight=1)

        # 1. Panel izq: Filtro y Tabla de boletas
        card_tabla = ctk.CTkFrame(main_container, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_tabla.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        lbl_sub_tabla = ctk.CTkLabel(
            card_tabla, text="✧ Registro de Ventas ✧",
            text_color="#D8BFD8", font=("Courier New", 12, "bold")
        )
        lbl_sub_tabla.pack(pady=(10, 6))

        # Barra de búsqueda / actualización
        filter_bar = ctk.CTkFrame(card_tabla, fg_color="#261844", corner_radius=8)
        filter_bar.pack(fill="x", padx=15, pady=(2, 8))

        self.entry_buscar = ctk.CTkEntry(
            filter_bar, placeholder_text="🔍 Filtrar por cliente o detalle...",
            height=30, fg_color="#1A112E", text_color="#E6E6FA",
            border_color="#523B8C", corner_radius=6
        )
        self.entry_buscar.pack(side="left", padx=(10, 6), pady=6, fill="x", expand=True)
        self.entry_buscar.bind("<KeyRelease>", lambda _: self.filtrar_tabla())

        btn_refrescar = ctk.CTkButton(
            filter_bar, text="↻ Actualizar",
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=105, height=30, corner_radius=6,
            command=self.cargar_boletas
        )
        btn_refrescar.pack(side="left", padx=(4, 10), pady=6)

        self._configurar_estilo_tabla()

        columnas = ("id", "cliente", "descripcion", "cantidad", "total", "fecha")
        self.tree = ttk.Treeview(card_tabla, columns=columnas, show="headings", style="Custom.Treeview")
        
        self.tree.heading("id", text="N°")
        self.tree.heading("cliente", text="Cliente")
        self.tree.heading("descripcion", text="Detalle")
        self.tree.heading("cantidad", text="Cant.")
        self.tree.heading("total", text="Total")
        self.tree.heading("fecha", text="Fecha")

        self.tree.column("id", width=45, anchor="center")
        self.tree.column("cliente", width=130, anchor="w")
        self.tree.column("descripcion", width=140, anchor="w")
        self.tree.column("cantidad", width=45, anchor="center")
        self.tree.column("total", width=80, anchor="center")
        self.tree.column("fecha", width=110, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=15, pady=(2, 14))
        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_boleta)

        # 2. Panel derecho: Visor de boleta y descarga PDF/TXT
        card_visor = ctk.CTkFrame(main_container, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_visor.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        lbl_visor = ctk.CTkLabel(
            card_visor, text="✧ Vista Previa ✧",
            text_color="#D8BFD8", font=("Courier New", 12, "bold")
        )
        lbl_visor.pack(pady=(10, 6))

        self.text_boleta = ctk.CTkTextbox(
            card_visor, fg_color="#1A112E", text_color="#E6E6FA",
            border_color="#523B8C", border_width=1, corner_radius=8,
            font=("Courier New", 10)
        )
        self.text_boleta.pack(fill="both", expand=True, padx=15, pady=(4, 10))
        self.text_boleta.insert("1.0", "Selecciona una boleta de la tabla\npara visualizarla y descargarla.")
        self.text_boleta.configure(state="disabled")

        # Botones de descarga PDF y TXT
        download_row = ctk.CTkFrame(card_visor, fg_color="transparent")
        download_row.pack(pady=(2, 14))

        btn_descargar_pdf = ctk.CTkButton(
            download_row, text="PDF",
            fg_color="#B22222", hover_color="#DC143C", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=145, height=35, corner_radius=8,
            command=self.descargar_pdf
        )
        btn_descargar_pdf.pack(side="left", padx=6)

        btn_descargar_txt = ctk.CTkButton(
            download_row, text="TXT",
            fg_color="#4682B4", hover_color="#5A9BD5", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), width=145, height=35, corner_radius=8,
            command=self.descargar_txt
        )
        btn_descargar_txt.pack(side="left", padx=6)

        self.todos_los_registros = []
        self.cargar_boletas()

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

    def cargar_boletas(self):
        try:
            pedidos = pedido_crud.obtener_todos_los_pedidos()
            self.todos_los_registros = []
            for p in pedidos:
                cliente = cliente_crud.buscar_cliente_por_id(p.cliente_id)
                nombre_cli = cliente.nombre if cliente else f"ID #{p.cliente_id}"
                fecha_fmt = p.fecha_creacion.strftime("%Y-%m-%d %H:%M") if p.fecha_creacion else ""
                self.todos_los_registros.append((
                    p.id, nombre_cli, p.descripcion, p.cantidad_menus, f"${p.total:,.0f}", fecha_fmt
                ))
            self._poblar_tabla(self.todos_los_registros)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar las boletas: {e}")

    def _poblar_tabla(self, filas):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for fila in filas:
            self.tree.insert("", "end", values=fila)

    def filtrar_tabla(self):
        texto = self.entry_buscar.get().strip().lower()
        if not texto:
            self._poblar_tabla(self.todos_los_registros)
            return
        filtradas = [
            f for f in self.todos_los_registros
            if texto in str(f[0]).lower() or texto in str(f[1]).lower() or texto in str(f[2]).lower()
        ]
        self._poblar_tabla(filtradas)

    def seleccionar_boleta(self, event):
        seleccion = self.tree.selection()
        if not seleccion:
            return
        valores = self.tree.item(seleccion[0], "values")
        pedido_id = int(valores[0])

        try:
            texto = boleta_service.reconstruir_boleta_desde_pedido(pedido_id)
            self.boleta_seleccionada_id = pedido_id
            self.texto_boleta_actual = texto

            self.text_boleta.configure(state="normal")
            self.text_boleta.delete("1.0", "end")
            self.text_boleta.insert("1.0", texto)
            self.text_boleta.configure(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def descargar_pdf(self):
        if not self.boleta_seleccionada_id or not self.texto_boleta_actual:
            messagebox.showwarning("Selección requerida", "Selecciona primero una boleta de la tabla izquierda.")
            return
        boleta_service.exportar_boleta_pdf(self.boleta_seleccionada_id, self.texto_boleta_actual)

    def descargar_txt(self):
        if not self.boleta_seleccionada_id or not self.texto_boleta_actual:
            messagebox.showwarning("Selección requerida", "Selecciona primero una boleta de la tabla izquierda.")
            return
        boleta_service.exportar_boleta_txt(self.boleta_seleccionada_id, self.texto_boleta_actual)