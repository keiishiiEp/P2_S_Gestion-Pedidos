import customtkinter as ctk
from tkinter import messagebox
from crud import cliente_crud, pedido_crud, menu_crud
from services import boleta_service

class CompraView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#2B1B4E")
        
        lbl_title = ctk.CTkLabel(
            self, 
            text="✦  PANEL DE VENTA, COSTOS & BOLETAS  ✦", 
            text_color="#E6E6FA", 
            font=("Courier New", 18, "bold")
        )
        lbl_title.pack(pady=(20, 12))
        
        # --- Tarjeta principal ---
        card_compra = ctk.CTkFrame(self, fg_color="#34225C", corner_radius=12, border_width=1, border_color="#523B8C")
        card_compra.pack(fill="both", expand=True, padx=40, pady=(6, 25))
        
        # lbl_sub = ctk.CTkLabel(card_compra, text="✧ Generar Nuevo Pedido & Calcular Boleta ✧", text_color="#D8BFD8", font=("Courier New", 14, "bold"))
        # lbl_sub.pack(pady=(16, 12))

        cols = ctk.CTkFrame(card_compra, fg_color="transparent")
        cols.pack(fill="both", expand=True, padx=25, pady=6)
        cols.grid_columnconfigure(0, weight=1)
        cols.grid_columnconfigure(1, weight=1)

        # Columna izq: Datos de la compra
        col_form = ctk.CTkFrame(cols, fg_color="transparent")
        col_form.grid(row=0, column=0, sticky="nsew", padx=(0, 14), pady=10)

        # Fila de Cliente
        cliente_row = ctk.CTkFrame(col_form, fg_color="transparent")
        cliente_row.pack(pady=6)

        self.diccionario_clientes = self._obtener_opciones_clientes()
        opciones_clientes = list(self.diccionario_clientes.values()) if self.diccionario_clientes else ["Sin clientes"]

        self.combo_clientes = ctk.CTkComboBox(
            cliente_row, values=opciones_clientes, width=220, height=35,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB",
            button_color="#9370DB", button_hover_color="#BA55D3",
            command=lambda _: self.actualizar_info_cliente()
        )
        self.combo_clientes.pack(side="left", padx=(0, 6))
        if opciones_clientes:
            self.combo_clientes.set(opciones_clientes[0])

        btn_nuevo_cliente = ctk.CTkButton(
            cliente_row, text="+ Nuevo", width=68, height=35,
            fg_color="#4682B4", hover_color="#5A9BD5", text_color="#FFFFFF",
            font=("Courier New", 11, "bold"), corner_radius=8,
            command=self.abrir_modal_cliente_rapido
        )
        btn_nuevo_cliente.pack(side="left", padx=(0, 6))

        btn_venta_rapida = ctk.CTkButton(
            cliente_row, text="⚡", width=38, height=35,
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 13, "bold"), corner_radius=8,
            command=self.usar_consumidor_final
        )
        btn_venta_rapida.pack(side="left")

        self.lbl_cliente_seleccionado = ctk.CTkLabel(
            col_form, text="", text_color="#B19CD9", font=("Courier New", 11, "italic")
        )
        self.lbl_cliente_seleccionado.pack(pady=(0, 6))

        # Fila de Menú
        menu_row = ctk.CTkFrame(col_form, fg_color="transparent")
        menu_row.pack(pady=6)

        self.diccionario_menus = self._obtener_opciones_menus()
        opciones_menus = list(self.diccionario_menus.values()) if self.diccionario_menus else ["No hay menús"]

        self.combo_menus = ctk.CTkComboBox(
            menu_row, values=opciones_menus, width=292, height=35,
            fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB",
            button_color="#9370DB", button_hover_color="#BA55D3",
            command=lambda _: self.actualizar_calculo_en_vivo()
        )
        self.combo_menus.pack(side="left", padx=(0, 6))
        if opciones_menus:
            self.combo_menus.set(opciones_menus[0])

        btn_refrescar = ctk.CTkButton(
            menu_row, text="↻", width=40, height=35,
            fg_color="#4E3380", hover_color="#6A5ACD", text_color="#FFFFFF",
            font=("Courier New", 14, "bold"), corner_radius=8,
            command=self.refrescar_listas
        )
        btn_refrescar.pack(side="left")

        # Fila Cantidad de Menús y Total
        # Fila Cantidad de Menús y Total ($)
        cant_total_row = ctk.CTkFrame(col_form, fg_color="transparent")
        cant_total_row.pack(pady=8)

        self.entry_menus_cant = ctk.CTkEntry(
            cant_total_row, placeholder_text="  Cant. Menús...", 
            width=160, height=36, fg_color="#1A112E", text_color="#E6E6FA", 
            border_color="#9370DB", corner_radius=8
        )
        self.entry_menus_cant.pack(side="left", padx=(0, 12))
        self.entry_menus_cant.bind("<KeyRelease>", lambda _: self.actualizar_calculo_en_vivo())

        self.entry_total = ctk.CTkEntry(
            cant_total_row, placeholder_text="  Total ($)...", 
            width=166, height=36, fg_color="#1A112E", text_color="#98FB98", 
            border_color="#9370DB", corner_radius=8, font=("Courier New", 13, "bold"),
            state="readonly"
        )
        self.entry_total.pack(side="left")

        # BOTÓN DE CONFIRMAR VENTA DEBAJO DE LOS INPUTS (EN COL_FORM)
        btn_procesar = ctk.CTkButton(
            col_form, text="Confirmar Venta", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 13, "bold"), width=338, height=40, corner_radius=8,
            command=self.procesar_compra
        )
        btn_procesar.pack(pady=(14, 6))

        # Columna der: PRE-BOLETA & Descuento de stock
        col_stock = ctk.CTkFrame(cols, fg_color="#2B1B4E", corner_radius=10, border_width=1, border_color="#523B8C")
        col_stock.grid(row=0, column=1, sticky="nsew", padx=(14, 0), pady=4)

        lbl_stock = ctk.CTkLabel(
            col_stock, text="✧ Pre-Boleta & Impacto en Stock ✧", 
            text_color="#D8BFD8", font=("Courier New", 12, "bold")
        )
        lbl_stock.pack(pady=(10, 4))

        self.text_consumo = ctk.CTkTextbox(
            col_stock, fg_color="#1A112E",
            text_color="#E6E6FA", border_color="#523B8C", corner_radius=8,
            font=("Courier New", 11)
        )
        self.text_consumo.pack(fill="both", expand=True, padx=14, pady=(4, 14))
        
        btn_procesar = ctk.CTkButton(
            card_compra, text="Confirmar Venta", 
            fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF",
            font=("Courier New", 13, "bold"), width=420, height=40, corner_radius=8,
            command=self.procesar_compra
        )
        btn_procesar.pack(pady=(10, 22))

        self.actualizar_info_cliente()
        self.actualizar_calculo_en_vivo()

    def _obtener_opciones_clientes(self):
        try:
            clientes = cliente_crud.obtener_clientes()
            return {c.id: f"[{c.id}] {c.nombre}" for c in clientes}
        except Exception:
            return {}

    def _obtener_cliente_id_seleccionado(self):
        seleccion = self.combo_clientes.get()
        if not seleccion or "Sin clientes" in seleccion or "[" not in seleccion:
            return None
        return int(seleccion.split("]")[0].replace("[", ""))

    def actualizar_info_cliente(self):
        c_id = self._obtener_cliente_id_seleccionado()
        if not c_id:
            self.lbl_cliente_seleccionado.configure(text="Cliente: Ninguno seleccionado (Usa '+ Nuevo' o '⚡')")
            return
        cliente = cliente_crud.buscar_cliente_por_id(c_id)
        if cliente:
            self.lbl_cliente_seleccionado.configure(text=f"✓ {cliente.nombre} ({cliente.email})")

    def usar_consumidor_final(self):
        try:
            cliente_gen = cliente_crud.obtener_o_crear_consumidor_final()
            self.refrescar_listas(cliente_id_seleccionar=cliente_gen.id)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def abrir_modal_cliente_rapido(self):
        modal = ctk.CTkToplevel(self)
        modal.title("Registro Rápido de Cliente")
        modal.geometry("380x240")
        modal.configure(fg_color="#2B1B4E")
        modal.grab_set()

        lbl = ctk.CTkLabel(modal, text="✦ REGISTRO RÁPIDO EN CAJA ✦", text_color="#E6E6FA", font=("Courier New", 14, "bold"))
        lbl.pack(pady=(15, 10))

        entry_nom = ctk.CTkEntry(modal, placeholder_text="  Nombre del cliente", width=310, height=34, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB")
        entry_nom.pack(pady=6)

        entry_mail = ctk.CTkEntry(modal, placeholder_text="  Correo electrónico", width=310, height=34, fg_color="#1A112E", text_color="#E6E6FA", border_color="#9370DB")
        entry_mail.pack(pady=6)

        def guardar_y_seleccionar():
            nom = entry_nom.get().strip()
            mail = entry_mail.get().strip()
            if not nom or not mail:
                messagebox.showwarning("Validación", "Ingresa nombre y correo.", parent=modal)
                return
            try:
                nuevo = cliente_crud.crear_cliente(nombre=nom, email=mail)
                self.refrescar_listas(cliente_id_seleccionar=nuevo.id)
                modal.destroy()
            except ValueError as ve:
                messagebox.showwarning("Validación", str(ve), parent=modal)
            except Exception as e:
                messagebox.showerror("Error", str(e), parent=modal)

        btn_ok = ctk.CTkButton(modal, text="Guardar", fg_color="#9370DB", hover_color="#BA55D3", text_color="#FFFFFF", font=("Courier New", 12, "bold"), width=220, height=34, command=guardar_y_seleccionar)
        btn_ok.pack(pady=14)

    def _obtener_opciones_menus(self):
        try:
            menus = menu_crud.obtener_todos_los_menus()
            return {m["id"]: f"[{m['id']}] {m['nombre']}" for m in menus}
        except Exception:
            return {}

    def refrescar_listas(self, cliente_id_seleccionar=None):
        self.diccionario_clientes = self._obtener_opciones_clientes()
        op_cli = list(self.diccionario_clientes.values()) if self.diccionario_clientes else ["Sin clientes"]
        self.combo_clientes.configure(values=op_cli)
        if cliente_id_seleccionar and cliente_id_seleccionar in self.diccionario_clientes:
            self.combo_clientes.set(self.diccionario_clientes[cliente_id_seleccionar])
        elif op_cli:
            self.combo_clientes.set(op_cli[0])
        self.actualizar_info_cliente()

        self.diccionario_menus = self._obtener_opciones_menus()
        op_men = list(self.diccionario_menus.values()) if self.diccionario_menus else ["No hay menús"]
        self.combo_menus.configure(values=op_men)
        if op_men:
            self.combo_menus.set(op_men[0])
        self.actualizar_calculo_en_vivo()

    def _obtener_menu_id_seleccionado(self):
        seleccion = self.combo_menus.get()
        if not seleccion or "No hay" in seleccion or "[" not in seleccion:
            return None
        return int(seleccion.split("]")[0].replace("[", ""))

    def _leer_cantidad(self) -> int:
        cant_str = self.entry_menus_cant.get().strip()
        try:
            cant = int(cant_str) if cant_str else 1
            return cant if cant > 0 else 1
        except ValueError:
            return 1

    def actualizar_calculo_en_vivo(self):
        self.text_consumo.delete("1.0", "end")
        menu_id = self._obtener_menu_id_seleccionado()
        if not menu_id:
            self.text_consumo.insert("end", "Selecciona un menú válido.")
            return

        cant = self._leer_cantidad()
        try:
            desglose = boleta_service.calcular_desglose_pedido(menu_id=menu_id, cantidad_menus=cant)
            self.entry_total.configure(state="normal")
            self.entry_total.delete(0, "end")
            self.entry_total.insert(0, str(desglose["total_final"]))
            self.entry_total.configure(state="readonly")

            lineas = [
                f"COSTOS ({cant}x {desglose['menu_nombre']}):",
                f"• Ingredientes: ${desglose['costo_ingredientes_total']:,.0f}",
                f"• Staff / M.O.: ${desglose['costo_staff_total']:,.0f}",
                f"• Neto + IVA  : ${desglose['subtotal_neto']:,.0f} + ${desglose['iva']:,.0f}",
                "-" * 34,
                "DESCUENTO EN STOCK:"
            ]
            for ing in desglose["consumo_ingredientes"]:
                lineas.append(f"• {ing['nombre']}: -{ing['consumo_total']} {ing['unidad_medida']} (Disp: {ing['stock_actual']})")

            self.text_consumo.insert("end", "\n".join(lineas))
        except Exception as e:
            self.text_consumo.insert("end", f"Aviso: {e}")

    def mostrar_ventana_boleta(self, pedido_id: int, texto_boleta: str):
        ventana = ctk.CTkToplevel(self)
        ventana.title(f"Boleta Electrónica N° {pedido_id:06d}")
        ventana.geometry("450x510")
        ventana.configure(fg_color="#2B1B4E")
        ventana.grab_set()

        lbl = ctk.CTkLabel(ventana, text="✦ BOLETA GENERADA CON ÉXITO ✦", text_color="#98FB98", font=("Courier New", 14, "bold"))
        lbl.pack(pady=(15, 8))

        textbox = ctk.CTkTextbox(
            ventana, width=400, height=340,
            fg_color="#1A112E", text_color="#E6E6FA",
            border_color="#9370DB", border_width=1, font=("Courier New", 11)
        )
        textbox.pack(padx=20, pady=5)
        textbox.insert("1.0", texto_boleta)
        textbox.configure(state="disabled")

        btn_row = ctk.CTkFrame(ventana, fg_color="transparent")
        btn_row.pack(pady=14)

        btn_pdf = ctk.CTkButton(
            btn_row, text="Descargar PDF", fg_color="#B22222", hover_color="#DC143C",
            text_color="#FFFFFF", font=("Courier New", 11, "bold"), width=125, height=34,
            command=lambda: boleta_service.exportar_boleta_pdf(pedido_id, texto_boleta)
        )
        btn_pdf.pack(side="left", padx=5)

        btn_txt = ctk.CTkButton(
            btn_row, text="Descargar TXT", fg_color="#4682B4", hover_color="#5A9BD5",
            text_color="#FFFFFF", font=("Courier New", 11, "bold"), width=125, height=34,
            command=lambda: boleta_service.exportar_boleta_txt(pedido_id, texto_boleta)
        )
        btn_txt.pack(side="left", padx=5)

        btn_cerrar = ctk.CTkButton(
            btn_row, text="Cerrar", fg_color="#4E3380", hover_color="#6A5ACD",
            text_color="#FFFFFF", font=("Courier New", 11, "bold"), width=90, height=34,
            command=ventana.destroy
        )
        btn_cerrar.pack(side="left", padx=5)

    def procesar_compra(self):
        try:
            cliente_id = self._obtener_cliente_id_seleccionado()
            if not cliente_id:
                messagebox.showwarning("Cliente requerido", "Selecciona un cliente, usa '+ Nuevo' o presiona '⚡'.")
                return

            cant_str = self.entry_menus_cant.get().strip()
            total_str = self.entry_total.get().strip()
            if not cant_str or not total_str:
                messagebox.showwarning("Validación", "Ingresa la cantidad de menús.")
                return

            cantidad_menus = int(cant_str)
            total = float(total_str)
            menu_id = self._obtener_menu_id_seleccionado()
            if not menu_id:
                messagebox.showwarning("Validación", "Debes seleccionar un menú válido.")
                return
            
            cliente = cliente_crud.buscar_cliente_por_id(cliente_id)
            if not cliente:
                messagebox.showwarning("Advertencia", "El cliente seleccionado ya no existe.")
                return

            desglose = boleta_service.calcular_desglose_pedido(menu_id=menu_id, cantidad_menus=cantidad_menus)
            
            pedido_creado = pedido_crud.registrar_pedido(
                cliente_id=cliente_id,
                menu_id=menu_id,
                cantidad_menus=cantidad_menus,
                total=total
            )
            
            boleta_txt = boleta_service.generar_texto_boleta(pedido_creado, cliente, desglose)
            self.mostrar_ventana_boleta(pedido_creado.id, boleta_txt)

            self.entry_menus_cant.delete(0, 'end')
            self.actualizar_calculo_en_vivo()
        except ValueError as ve:
            messagebox.showwarning("No se pudo procesar", str(ve))
        except Exception as e:
            messagebox.showerror("Error", str(e))