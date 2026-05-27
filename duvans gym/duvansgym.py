import tkinter as tk
from tkinter import messagebox, ttk

ARCHIVO_ADMIN      = "admin.txt"
ARCHIVO_INVENTARIO = "inventario.txt"
LIMITE_BAJO_STOCK  = 10

COLOR_FONDO    = "#111418"
COLOR_PANEL    = "#1C2128"
COLOR_TARJETA  = "#252D38"
COLOR_ACENTO   = "#F97316"
COLOR_HOVER    = "#EA6A0A"
COLOR_TEXTO    = "#E8EDF2"
COLOR_SUBTEXTO = "#8B949E"
COLOR_PELIGRO  = "#EF4444"
COLOR_OK       = "#22C55E"
COLOR_BORDE    = "#30363D"
COLOR_ADVERTENCIA = "#FBBF24"


def inicializar_inventario():
    try:
        archivo = open(ARCHIVO_INVENTARIO, "r")
        vacio = archivo.read().strip() == ""
        archivo.close()
        if not vacio:
            return
    except FileNotFoundError:
        pass
    archivo = open(ARCHIVO_INVENTARIO, "w")
    for p in ["creatina","proteina_whey","aminoacidos","cafeina","pre_entreno",
              "vitamina_c","ginseng","omega_3"]:
        archivo.write(p + ":0\n")
    archivo.close()

def leer_inventario():
    productos = []
    archivo = open(ARCHIVO_INVENTARIO, "r")
    for linea in archivo:
        linea = linea.strip()
        if linea:
            partes = linea.split(":")
            productos.append({"clave": partes[0], "cantidad": int(partes[1])})
    archivo.close()
    return productos

def guardar_nueva_cantidad(producto, nueva_cantidad):
    productos = leer_inventario()
    archivo = open(ARCHIVO_INVENTARIO, "w")
    for p in productos:
        cant = nueva_cantidad if p["clave"] == producto else p["cantidad"]
        archivo.write(p["clave"] + ":" + str(cant) + "\n")
    archivo.close()


# agregar un producto

def agregar_producto_nuevo(nombre_clave, cantidad_inicial):
    archivo = open(ARCHIVO_INVENTARIO, "a")   # "a" = append, agrega al final
    archivo.write(nombre_clave + ":" + str(cantidad_inicial) + "\n")
    archivo.close()

 
# eliminar un producto

def eliminar_producto(clave_eliminar):
    productos = leer_inventario()
    archivo = open(ARCHIVO_INVENTARIO, "w")
    for p in productos:
        if p["clave"] != clave_eliminar:
            archivo.write(p["clave"] + ":" + str(p["cantidad"]) + "\n")
    archivo.close()


# verificar si un producto ya existe

def producto_existe(clave):
    for p in leer_inventario():
        if p["clave"] == clave:
            return True
    return False

def existe_administrador():
    try:
        archivo = open(ARCHIVO_ADMIN, "r")
        contenido = archivo.read().strip()
        archivo.close()
        return contenido != ""
    except:
        return False

def leer_credenciales():
    archivo = open(ARCHIVO_ADMIN, "r")
    lineas = archivo.read().strip().splitlines()
    archivo.close()
    return (lineas[0] if lineas else "", lineas[1] if len(lineas) > 1 else "")

def guardar_credenciales(usuario, contrasena):
    archivo = open(ARCHIVO_ADMIN, "w")
    archivo.write(usuario + "\n")
    archivo.write(contrasena + "\n")
    archivo.close()

def nombre_display(clave):
    return clave.replace("_", " ").title()

def estado_stock(cantidad):
    if cantidad == 0:
        return "⛔ Sin stock", COLOR_PELIGRO
    if cantidad <= LIMITE_BAJO_STOCK:
        return "⚠ Stock bajo", COLOR_ADVERTENCIA
    return "✅ OK", COLOR_OK


def boton(padre, texto, comando, color=None, ancho=18, alto=2):
    bg    = color or COLOR_ACENTO
    hover = COLOR_HOVER if bg == COLOR_ACENTO else "#374151"
    b = tk.Button(padre, text=texto, command=comando,
                  bg=bg, fg=COLOR_TEXTO, font=("Segoe UI", 10, "bold"),
                  relief="flat", bd=0, cursor="hand2",
                  width=ancho, height=alto,
                  activebackground=hover, activeforeground=COLOR_TEXTO)
    b.bind("<Enter>", lambda e: b.config(bg=hover))
    b.bind("<Leave>", lambda e: b.config(bg=bg))
    return b

def entrada(padre, placeholder="", ancho=28, mostrar=None):
    frame = tk.Frame(padre, bg=COLOR_TARJETA, bd=0,
                     highlightthickness=1, highlightbackground=COLOR_BORDE)
    kw = dict(font=("Segoe UI", 11), bg=COLOR_TARJETA, fg=COLOR_TEXTO,
              relief="flat", bd=6, width=ancho,
              insertbackground=COLOR_ACENTO, selectbackground=COLOR_ACENTO)
    if mostrar:
        kw["show"] = mostrar
    e = tk.Entry(frame, **kw)
    e.pack(fill="x")

    if placeholder:
        e.insert(0, placeholder)
        e.config(fg=COLOR_SUBTEXTO)

        def on_focus_in(ev):
            if e.get() == placeholder:
                e.delete(0, "end")
                e.config(fg=COLOR_TEXTO)
                if mostrar:
                    e.config(show=mostrar)
            frame.config(highlightbackground=COLOR_ACENTO)

        def on_focus_out(ev):
            if e.get() == "":
                e.insert(0, placeholder)
                e.config(fg=COLOR_SUBTEXTO)
                if mostrar:
                    e.config(show="")
            frame.config(highlightbackground=COLOR_BORDE)

        e.bind("<FocusIn>",  on_focus_in)
        e.bind("<FocusOut>", on_focus_out)

    return frame, e

def encabezado(padre, titulo, subtitulo):
    tk.Label(padre, text=titulo, font=("Segoe UI", 15, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO, anchor="w").pack(fill="x", pady=(0, 4))
    tk.Label(padre, text=subtitulo, font=("Segoe UI", 9),
             bg=COLOR_FONDO, fg=COLOR_SUBTEXTO, anchor="w").pack(fill="x", pady=(0, 16))

def logo(padre):
    f = tk.Frame(padre, bg=COLOR_PANEL)
    tk.Label(f, text="💪",         font=("Segoe UI", 28), bg=COLOR_PANEL, fg=COLOR_ACENTO).pack()
    tk.Label(f, text="DUVANS GYM", font=("Segoe UI", 20, "bold"), bg=COLOR_PANEL, fg=COLOR_TEXTO).pack()
    tk.Label(f, text="Sistema de Inventario v3.0",
             font=("Segoe UI", 9), bg=COLOR_PANEL, fg=COLOR_SUBTEXTO).pack()
    return f


# VENTANA PRINCIPAL

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Duvans Gym — Inventario")
        self.configure(bg=COLOR_FONDO)
        self.resizable(False, False)
        self._centrar(520, 660)
        self.frame_actual = None
        inicializar_inventario()
        primera_pantalla = PantallaRegistro if not existe_administrador() else PantallaLogin
        self.mostrar(primera_pantalla)

    def _centrar(self, w, h):
        self.update_idletasks()
        x = (self.winfo_screenwidth()  - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def mostrar(self, ClasePantalla, **kwargs):
        if self.frame_actual:
            self.frame_actual.destroy()
        self.frame_actual = ClasePantalla(self, **kwargs)
        self.frame_actual.pack(fill="both", expand=True)


# BASE: pantalla recargable

class PantallaRecargable(tk.Frame):
    def __init__(self, master, bg=COLOR_FONDO):
        super().__init__(master, bg=bg)
        self._build()

    def _build(self):
        pass

    def _recargar(self):
        for w in self.winfo_children():
            w.destroy()
        self._build()


# PANTALLA: REGISTRO
 
class PantallaRegistro(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=COLOR_PANEL)
        self._build()

    def _build(self):
        tk.Frame(self, bg=COLOR_ACENTO, height=5).pack(fill="x")
        c = tk.Frame(self, bg=COLOR_PANEL, padx=60, pady=40)
        c.pack(fill="both", expand=True)

        logo(c).pack(pady=(0, 24))
        tk.Frame(c, bg=COLOR_BORDE, height=1).pack(fill="x", pady=(0, 24))

        tk.Label(c, text="Crear administrador", font=("Segoe UI", 14, "bold"),
                 bg=COLOR_PANEL, fg=COLOR_ACENTO, anchor="w").pack(fill="x")
        tk.Label(c, text="Primera vez — define tus credenciales",
                 font=("Segoe UI", 9), bg=COLOR_PANEL, fg=COLOR_SUBTEXTO, anchor="w"
                 ).pack(fill="x", pady=(2, 20))

        for etiq, ph, attr, show in [
            ("Usuario",             "Ej: duvan",            "_eu", None),
            ("Contraseña",          "Mínimo 4 caracteres",  "_ep", "●"),
            ("Confirmar contraseña","Repite la contraseña", "_ec", "●"),
        ]:
            tk.Label(c, text=etiq, font=("Segoe UI", 10), bg=COLOR_PANEL,
                     fg=COLOR_TEXTO, anchor="w").pack(fill="x")
            frame, e = entrada(c, ph, mostrar=show)
            frame.pack(fill="x", pady=(4, 14))
            setattr(self, attr, e)

        self._msg = tk.Label(c, text="", bg=COLOR_PANEL, fg=COLOR_PELIGRO,
                             font=("Segoe UI", 9))
        self._msg.pack(pady=(0, 8))
        boton(c, "REGISTRAR Y ENTRAR", self._registrar, ancho=30, alto=2).pack(fill="x")

    def _registrar(self):
        u = self._eu.get().strip()
        p = self._ep.get().strip()
        c = self._ec.get().strip()
        placeholders = {"Ej: duvan", "Mínimo 4 caracteres", "Repite la contraseña"}
        if u in placeholders: u = ""
        if p in placeholders: p = ""
        if c in placeholders: c = ""

        if not u:
            self._msg.config(text="⚠ El usuario no puede estar vacío."); return
        if len(p) < 4:
            self._msg.config(text="⚠ La contraseña debe tener al menos 4 caracteres."); return
        if p != c:
            self._msg.config(text="⚠ Las contraseñas no coinciden."); return

        guardar_credenciales(u, p)
        messagebox.showinfo("Listo", f"Administrador '{u}' registrado correctamente.")
        self.master.mostrar(PantallaLogin)


# PANTALLA: LOGIN
 
class PantallaLogin(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=COLOR_PANEL)
        self._intentos = 0
        self._build()

    def _build(self):
        tk.Frame(self, bg=COLOR_ACENTO, height=5).pack(fill="x")
        c = tk.Frame(self, bg=COLOR_PANEL, padx=60, pady=50)
        c.pack(fill="both", expand=True)

        logo(c).pack(pady=(0, 30))
        tk.Frame(c, bg=COLOR_BORDE, height=1).pack(fill="x", pady=(0, 30))

        tk.Label(c, text="Iniciar sesión", font=("Segoe UI", 14, "bold"),
                 bg=COLOR_PANEL, fg=COLOR_TEXTO, anchor="w").pack(fill="x")
        tk.Label(c, text="Solo personal autorizado",
                 font=("Segoe UI", 9), bg=COLOR_PANEL, fg=COLOR_SUBTEXTO, anchor="w"
                 ).pack(fill="x", pady=(2, 24))

        tk.Label(c, text="Usuario", font=("Segoe UI", 10), bg=COLOR_PANEL,
                 fg=COLOR_TEXTO, anchor="w").pack(fill="x")
        fu, self._eu = entrada(c, "Tu usuario")
        fu.pack(fill="x", pady=(4, 14))

        tk.Label(c, text="Contraseña", font=("Segoe UI", 10), bg=COLOR_PANEL,
                 fg=COLOR_TEXTO, anchor="w").pack(fill="x")
        fp, self._ep = entrada(c, "Tu contraseña", mostrar="●")
        fp.pack(fill="x", pady=(4, 24))

        self._msg = tk.Label(c, text="", bg=COLOR_PANEL, fg=COLOR_PELIGRO,
                             font=("Segoe UI", 9))
        self._msg.pack(pady=(0, 8))
        boton(c, "ENTRAR →", self._login, ancho=30, alto=2).pack(fill="x")
        self.bind_all("<Return>", lambda e: self._login())

    def _login(self):
        u = self._eu.get().strip()
        p = self._ep.get().strip()
        if u == "Tu usuario":    u = ""
        if p == "Tu contraseña": p = ""

        ug, pg = leer_credenciales()
        if u == ug and p == pg:
            self.master.mostrar(PantallaMenu)
        else:
            self._intentos += 1
            restantes = 3 - self._intentos
            if restantes <= 0:
                messagebox.showerror("Bloqueado",
                    "Demasiados intentos fallidos.\nEl sistema se cerrará.")
                self.master.destroy()
            else:
                self._msg.config(text=f"⚠ Credenciales incorrectas. Intentos restantes: {restantes}")
                self._ep.delete(0, "end")


# PANTALLA: MENÚ PRINCIPAL

class PantallaMenu(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=COLOR_FONDO)
        self._build()

    def _build(self):
        sidebar = tk.Frame(self, bg=COLOR_PANEL, width=180)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="💪", font=("Segoe UI", 24),
                 bg=COLOR_PANEL, fg=COLOR_ACENTO).pack(pady=(30, 4))
        tk.Label(sidebar, text="DUVANS\nGYM", font=("Segoe UI", 13, "bold"),
                 bg=COLOR_PANEL, fg=COLOR_TEXTO, justify="center").pack()
        tk.Frame(sidebar, bg=COLOR_BORDE, height=1).pack(fill="x", padx=16, pady=20)

        opciones = [
            ("📋  Inventario",        PantallaInventario,      {}),
            ("🔍  Buscar",            PantallaBuscar,          {}),
            ("➕  Agregar stock",     PantallaOperacion,       {"modo": "agregar"}),
            ("➖  Descontar",         PantallaOperacion,       {"modo": "descontar"}),
            ("✏️   Fijar cantidad",    PantallaOperacion,       {"modo": "fijar"}),
            ("⚠️   Stock bajo",        PantallaBajoStock,       {}),
            ("🆕  Nuevo producto",    PantallaNuevoProducto,   {}),   # <-- NUEVO
        ]

        for texto, pantalla, kwargs in opciones:
            b = tk.Button(sidebar, text=texto, anchor="w",
                          bg=COLOR_PANEL, fg=COLOR_TEXTO,
                          font=("Segoe UI", 10), relief="flat", bd=0,
                          padx=20, pady=10, cursor="hand2",
                          activebackground=COLOR_TARJETA, activeforeground=COLOR_ACENTO,
                          command=lambda p=pantalla, kw=kwargs: self._ir(p, **kw))
            b.pack(fill="x")
            b.bind("<Enter>", lambda e, btn=b: btn.config(bg=COLOR_TARJETA, fg=COLOR_ACENTO))
            b.bind("<Leave>", lambda e, btn=b: btn.config(bg=COLOR_PANEL,   fg=COLOR_TEXTO))

        tk.Frame(sidebar, bg=COLOR_BORDE, height=1).pack(fill="x", padx=16, pady=20)
        tk.Button(sidebar, text="🚪  Cerrar sesión", anchor="w",
                  bg=COLOR_PANEL, fg=COLOR_PELIGRO, font=("Segoe UI", 10),
                  relief="flat", bd=0, padx=20, pady=10, cursor="hand2",
                  activebackground=COLOR_TARJETA, activeforeground=COLOR_PELIGRO,
                  command=lambda: self.master.mostrar(PantallaLogin)
                  ).pack(fill="x", side="bottom", pady=10)

        self._area = tk.Frame(self, bg=COLOR_FONDO)
        self._area.pack(side="left", fill="both", expand=True)
        self._ir(PantallaInventario)

    def _ir(self, Clase, **kwargs):
        for w in self._area.winfo_children():
            w.destroy()
        Clase(self._area, **kwargs).pack(fill="both", expand=True, padx=20, pady=20)


# PANTALLA: INVENTARIO COMPLETO

class PantallaInventario(PantallaRecargable):
    def _build(self):
        encabezado(self, "Inventario completo", "Todos los productos registrados")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Gym.Treeview",
                        background=COLOR_TARJETA, foreground=COLOR_TEXTO,
                        fieldbackground=COLOR_TARJETA, rowheight=34,
                        borderwidth=0, font=("Segoe UI", 10))
        style.configure("Gym.Treeview.Heading",
                        background=COLOR_PANEL, foreground=COLOR_ACENTO,
                        font=("Segoe UI", 10, "bold"), relief="flat")
        style.map("Gym.Treeview",
                  background=[("selected", COLOR_ACENTO)],
                  foreground=[("selected", "#fff")])

        cols = ("Producto", "Categoría", "Cantidad", "Estado")
        tree = ttk.Treeview(self, columns=cols, show="headings",
                            style="Gym.Treeview", height=12)
        for col, ancho in zip(cols, [170, 130, 90, 130]):
            tree.heading(col, text=col)
            tree.column(col, width=ancho, anchor="w" if col == "Producto" else "center")

        deportivos = {"creatina","proteina_whey","aminoacidos","cafeina","pre_entreno"}
        for p in leer_inventario():
            cat = "Deportivo" if p["clave"] in deportivos else "Salud / Otros"
            texto_estado, _ = estado_stock(p["cantidad"])
            tag = "vacio" if p["cantidad"] == 0 else \
                  "bajo"  if p["cantidad"] <= LIMITE_BAJO_STOCK else "ok"
            tree.insert("", "end",
                        values=(nombre_display(p["clave"]), cat, p["cantidad"], texto_estado),
                        tags=(tag,))

        tree.tag_configure("vacio", foreground=COLOR_PELIGRO)
        tree.tag_configure("bajo",  foreground=COLOR_ADVERTENCIA)
        tree.tag_configure("ok",    foreground=COLOR_OK)
        tree.pack(fill="both", expand=True)

        boton(self, "🔄  Actualizar", self._recargar,
              color=COLOR_TARJETA, ancho=16, alto=1).pack(pady=(12, 0))


# PANTALLA: BUSCAR PRODUCTO

class PantallaBuscar(tk.Frame):
    def __init__(self, master):
        super().__init__(master, bg=COLOR_FONDO)
        self._build()

    def _build(self):
        encabezado(self, "Buscar producto", "Busca por nombre completo o parcial")

        f = tk.Frame(self, bg=COLOR_FONDO)
        f.pack(fill="x")
        frame_e, self._e = entrada(f, "Escribe el nombre del producto...")
        frame_e.pack(side="left", fill="x", expand=True, padx=(0, 10))
        boton(f, "Buscar", self._buscar, ancho=10, alto=1).pack(side="left")
        self.bind_all("<Return>", lambda e: self._buscar())

        self._result = tk.Frame(self, bg=COLOR_TARJETA,
                                highlightthickness=1, highlightbackground=COLOR_BORDE)
        self._result.pack(fill="x", pady=20)
        tk.Label(self._result, text="Ingresa un nombre y presiona Buscar",
                 bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO, font=("Segoe UI", 10), pady=30).pack()

    def _buscar(self):
        termino = self._e.get().strip().lower().replace(" ", "_")
        for w in self._result.winfo_children():
            w.destroy()

        encontrado = next(
            (p for p in leer_inventario() if termino in p["clave"]),
            None
        )

        if encontrado:
            cant = encontrado["cantidad"]
            texto_estado, color = estado_stock(cant)
            tk.Label(self._result, text=nombre_display(encontrado["clave"]),
                     bg=COLOR_TARJETA, fg=COLOR_TEXTO,
                     font=("Segoe UI", 16, "bold"), pady=16).pack()
            tk.Label(self._result, text=f"{cant} unidades en stock",
                     bg=COLOR_TARJETA, fg=color, font=("Segoe UI", 13), pady=8).pack()
            tk.Frame(self._result, bg=COLOR_BORDE, height=1).pack(fill="x", padx=20, pady=8)
            tk.Label(self._result, text=texto_estado, bg=COLOR_TARJETA,
                     fg=color, font=("Segoe UI", 9), pady=8).pack()
        else:
            tk.Label(self._result,
                     text="❌  Producto no encontrado\nVerifica el nombre e intenta de nuevo",
                     bg=COLOR_TARJETA, fg=COLOR_PELIGRO,
                     font=("Segoe UI", 10), pady=30, justify="center").pack()


# PANTALLA: OPERACIONES DE STOCK

MODOS = {
    "agregar":   ("Agregar al stock",    "Entrada de mercancía — suma unidades",   "➕  Agregar unidades"),
    "descontar": ("Descontar del stock", "Venta o consumo — resta unidades",        "➖  Descontar unidades"),
    "fijar":     ("Fijar cantidad",      "Reemplaza el stock con un valor exacto",  "✏️   Fijar cantidad"),
}

class PantallaOperacion(tk.Frame):
    def __init__(self, master, modo="agregar"):
        super().__init__(master, bg=COLOR_FONDO)
        self._modo     = modo
        self._productos = leer_inventario()
        self._nombres   = [nombre_display(p["clave"]) for p in self._productos]
        self._build()

    def _build(self):
        titulo, subtitulo, btn_txt = MODOS[self._modo]
        encabezado(self, titulo, subtitulo)

        card = tk.Frame(self, bg=COLOR_TARJETA, highlightthickness=1,
                        highlightbackground=COLOR_BORDE, padx=24, pady=24)
        card.pack(fill="x")

        tk.Label(card, text="Producto", bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 9), anchor="w").pack(fill="x", pady=(0, 4))
        self._var = tk.StringVar(value=self._nombres[0])
        menu = tk.OptionMenu(card, self._var, *self._nombres)
        menu.config(bg=COLOR_PANEL, fg=COLOR_TEXTO, font=("Segoe UI", 11),
                    relief="flat", bd=0, activebackground=COLOR_ACENTO,
                    activeforeground=COLOR_TEXTO, width=24,
                    highlightthickness=1, highlightbackground=COLOR_BORDE)
        menu["menu"].config(bg=COLOR_PANEL, fg=COLOR_TEXTO, font=("Segoe UI", 10),
                            relief="flat", activebackground=COLOR_ACENTO,
                            activeforeground=COLOR_TEXTO)
        menu.pack(fill="x", pady=(0, 16))

        tk.Label(card, text="Cantidad (unidades)", bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 9), anchor="w").pack(fill="x", pady=(0, 4))
        _, self._ecant = entrada(card, "Ej: 20")
        self._ecant.master.pack(fill="x", pady=(0, 20))

        self._msg = tk.Label(card, text="", bg=COLOR_TARJETA,
                             fg=COLOR_PELIGRO, font=("Segoe UI", 9))
        self._msg.pack(pady=(0, 8))
        boton(card, btn_txt, self._confirmar, ancho=28, alto=2).pack(fill="x")

    def _validar_cantidad(self, solo_positivo=True):
        txt = self._ecant.get().strip()
        if txt in ["Ej: 20", ""]:
            self._msg.config(text="⚠ Ingresa una cantidad.")
            return None
        if not txt.isdigit() or (solo_positivo and int(txt) <= 0):
            self._msg.config(text="⚠ Ingresa un número entero positivo.")
            return None
        return int(txt)

    def _producto_seleccionado(self):
        nombre_sel = self._var.get()
        return next(p for p in self._productos if nombre_display(p["clave"]) == nombre_sel)

    def _confirmar(self):
        prod   = self._producto_seleccionado()
        nombre = nombre_display(prod["clave"])

        if self._modo == "agregar":
            cant = self._validar_cantidad()
            if cant is None: return
            nueva = prod["cantidad"] + cant
            guardar_nueva_cantidad(prod["clave"], nueva)
            messagebox.showinfo("Hecho ✅",
                f"{nombre}\nStock anterior: {prod['cantidad']} → Nuevo stock: {nueva}")

        elif self._modo == "descontar":
            cant = self._validar_cantidad()
            if cant is None: return
            if cant > prod["cantidad"]:
                self._msg.config(text=f"⚠ Stock insuficiente. Disponible: {prod['cantidad']} und.")
                return
            nueva = prod["cantidad"] - cant
            aviso = "\n⚠ Stock bajo — considera pedir más." if nueva <= LIMITE_BAJO_STOCK else ""
            guardar_nueva_cantidad(prod["clave"], nueva)
            messagebox.showinfo("Hecho ✅",
                f"{nombre}\nStock anterior: {prod['cantidad']} → Nuevo stock: {nueva}{aviso}")

        elif self._modo == "fijar":
            cant = self._validar_cantidad(solo_positivo=False)
            if cant is None: return
            guardar_nueva_cantidad(prod["clave"], cant)
            messagebox.showinfo("Hecho ✅", f"{nombre}\nCantidad actualizada a: {cant} unidades.")

        self._ecant.delete(0, "end")
        self._msg.config(text="")
        self._productos = leer_inventario()


# PANTALLA: STOCK BAJO

class PantallaBajoStock(PantallaRecargable):
    def _build(self):
        encabezado(self, "Alertas de stock",
                   f"Productos con {LIMITE_BAJO_STOCK} unidades o menos")

        bajos = [p for p in leer_inventario() if p["cantidad"] <= LIMITE_BAJO_STOCK]

        if not bajos:
            card = tk.Frame(self, bg=COLOR_TARJETA, highlightthickness=1,
                            highlightbackground=COLOR_BORDE, padx=24, pady=40)
            card.pack(fill="x")
            tk.Label(card, text="✅  Todo el inventario está bien abastecido",
                     bg=COLOR_TARJETA, fg=COLOR_OK, font=("Segoe UI", 11, "bold")).pack()
            return

        for p in bajos:
            texto_estado, color = estado_stock(p["cantidad"])
            fila = tk.Frame(self, bg=COLOR_TARJETA, highlightthickness=1,
                            highlightbackground=color, padx=20, pady=14)
            fila.pack(fill="x", pady=4)
            tk.Label(fila, text=nombre_display(p["clave"]),
                     bg=COLOR_TARJETA, fg=COLOR_TEXTO,
                     font=("Segoe UI", 11, "bold"), anchor="w").pack(
                         side="left", fill="x", expand=True)
            tk.Label(fila, text=texto_estado, bg=COLOR_TARJETA,
                     fg=color, font=("Segoe UI", 10, "bold")).pack(side="right")

        boton(self, "🔄  Actualizar", self._recargar,
              color=COLOR_TARJETA, ancho=16, alto=1).pack(pady=(16, 0))


# PANTALLA: NUEVO PRODUCTO  ← NUEVA

class PantallaNuevoProducto(PantallaRecargable):
    def _build(self):
        encabezado(self, "Nuevo producto",
                   "Agrega un producto al inventario o elimina uno existente")

        # ---- Sección: agregar ----
        tk.Label(self, text="Agregar producto nuevo",
                 bg=COLOR_FONDO, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 9, "bold"), anchor="w").pack(fill="x", pady=(0, 6))

        card_add = tk.Frame(self, bg=COLOR_TARJETA, highlightthickness=1,
                            highlightbackground=COLOR_BORDE, padx=24, pady=20)
        card_add.pack(fill="x")

        # Nombre del producto
        tk.Label(card_add, text="Nombre del producto",
                 bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 9), anchor="w").pack(fill="x", pady=(0, 4))
        tk.Label(card_add,
                 text="Solo letras y espacios — los espacios se guardan como guion bajo ( _ )",
                 bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 8), anchor="w").pack(fill="x", pady=(0, 4))
        _, self._enombre = entrada(card_add, "Ej: bcaa, colágeno, zinc...")
        self._enombre.master.pack(fill="x", pady=(0, 14))

        # Cantidad inicial
        tk.Label(card_add, text="Cantidad inicial (unidades)",
                 bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 9), anchor="w").pack(fill="x", pady=(0, 4))
        _, self._ecant = entrada(card_add, "Ej: 0  (puedes dejarlo en 0)")
        self._ecant.master.pack(fill="x", pady=(0, 16))

        self._msg_add = tk.Label(card_add, text="", bg=COLOR_TARJETA,
                                 fg=COLOR_PELIGRO, font=("Segoe UI", 9))
        self._msg_add.pack(pady=(0, 8))
        boton(card_add, "➕  Guardar nuevo producto", self._guardar_nuevo,
              ancho=30, alto=2).pack(fill="x")

        # ---- Separador ----
        tk.Frame(self, bg=COLOR_BORDE, height=1).pack(fill="x", pady=18)

        # ---- Sección: eliminar ----
        tk.Label(self, text="Eliminar producto existente",
                 bg=COLOR_FONDO, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 9, "bold"), anchor="w").pack(fill="x", pady=(0, 6))

        card_del = tk.Frame(self, bg=COLOR_TARJETA, highlightthickness=1,
                            highlightbackground=COLOR_BORDE, padx=24, pady=20)
        card_del.pack(fill="x")

        tk.Label(card_del, text="Producto a eliminar",
                 bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO,
                 font=("Segoe UI", 9), anchor="w").pack(fill="x", pady=(0, 4))

        productos = leer_inventario()
        nombres   = [nombre_display(p["clave"]) for p in productos]

        self._var_del = tk.StringVar(value=nombres[0] if nombres else "")
        menu_del = tk.OptionMenu(card_del, self._var_del, *nombres)
        menu_del.config(bg=COLOR_PANEL, fg=COLOR_TEXTO, font=("Segoe UI", 11),
                        relief="flat", bd=0, activebackground=COLOR_PELIGRO,
                        activeforeground=COLOR_TEXTO, width=24,
                        highlightthickness=1, highlightbackground=COLOR_BORDE)
        menu_del["menu"].config(bg=COLOR_PANEL, fg=COLOR_TEXTO, font=("Segoe UI", 10),
                                relief="flat", activebackground=COLOR_PELIGRO,
                                activeforeground=COLOR_TEXTO)
        menu_del.pack(fill="x", pady=(0, 16))

        self._msg_del = tk.Label(card_del, text="", bg=COLOR_TARJETA,
                                 fg=COLOR_PELIGRO, font=("Segoe UI", 9))
        self._msg_del.pack(pady=(0, 8))
        boton(card_del, "🗑  Eliminar producto", self._eliminar,
              color=COLOR_PELIGRO, ancho=30, alto=2).pack(fill="x")

    # guardar nuevo producto 
    def _guardar_nuevo(self):
        nombre_raw = self._enombre.get().strip()
        cant_raw   = self._ecant.get().strip()

        # Limpiar placeholder
        if nombre_raw in ("Ej: bcaa, colágeno, zinc...", ""):
            self._msg_add.config(text="⚠ Escribe el nombre del producto."); return

        # Convertir nombre a clave: minúsculas y espacios → guion bajo
        clave = nombre_raw.lower().replace(" ", "_")

        # Validar que solo tenga letras y guiones bajos
        clave_sin_guiones = clave.replace("_", "")
        if not clave_sin_guiones.isalpha():
            self._msg_add.config(text="⚠ El nombre solo puede tener letras y espacios."); return

        # Verificar que no exista ya
        if producto_existe(clave):
            self._msg_add.config(
                text=f"⚠ '{nombre_display(clave)}' ya existe en el inventario."); return

        # Validar cantidad
        if cant_raw in ("Ej: 0  (puedes dejarlo en 0)", ""):
            cant_raw = "0"
        if not cant_raw.isdigit():
            self._msg_add.config(text="⚠ La cantidad debe ser un número entero."); return

        cantidad = int(cant_raw)

        # Guardar y confirmar
        agregar_producto_nuevo(clave, cantidad)
        messagebox.showinfo("Producto agregado ✅",
            f"'{nombre_display(clave)}' fue agregado al inventario\n"
            f"con {cantidad} unidades iniciales.")

        # Limpiar campos y recargar pantalla
        self._recargar()

    #   eliminar producto 
    def _eliminar(self):
        nombre_sel = self._var_del.get()
        if not nombre_sel:
            self._msg_del.config(text="⚠ No hay productos para eliminar."); return

        # Convertir nombre display → clave
        clave = nombre_sel.lower().replace(" ", "_")

        # Pedir confirmación antes de eliminar
        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Seguro que quieres eliminar '{nombre_sel}' del inventario?\n\n"
            "Esta acción no se puede deshacer."
        )
        if not confirmar:
            return

        eliminar_producto(clave)
        messagebox.showinfo("Eliminado ✅", f"'{nombre_sel}' fue eliminado del inventario.")
        self._recargar()


# PUNTO DE ENTRADA
if __name__ == "__main__":
    App().mainloop()
