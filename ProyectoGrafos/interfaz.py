import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import math
from grafo import Grafo
from bfs import bfs, bfs_nivel
from prim import prim

BG_DARK      = "#0f1117"
BG_PANEL     = "#1a1d2e"
BG_CARD      = "#252840"
ACCENT_GREEN = "#00d4aa"
ACCENT_BLUE  = "#4f8ef7"
ACCENT_PINK  = "#f74f8e"
ACCENT_GOLD  = "#f7c44f"
TEXT_MAIN    = "#e8eaf6"
TEXT_DIM     = "#7986a8"
NODE_COLOR   = "#3a3f6e"
NODE_BORDER  = "#4f8ef7"
EDGE_COLOR   = "#334455"

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🚲 BiciRed — Sistema Inteligente de Préstamo")
        self.geometry("1280x780")
        self.minsize(1100, 680)
        self.configure(bg=BG_DARK)
        self.grafo = Grafo()
        self.grafo.cargar_ejemplo()
        self.nodo_arrastrado = None
        self.nodo_offset = (0, 0)
        self.modo = "normal"
        self.arista_origen = None
        self.ruta_destacada = []
        self.aristas_mst = []
        self.visitados_animacion = []
        self._build_ui()
        self._dibujar_grafo()

    def _build_ui(self):
        self._build_topbar()
        contenedor = tk.Frame(self, bg=BG_DARK)
        contenedor.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self._build_panel_izq(contenedor)
        self._build_canvas(contenedor)
        self._build_panel_der(contenedor)

    def _build_topbar(self):
        bar = tk.Frame(self, bg=BG_PANEL, height=56)
        bar.pack(fill="x")
        bar.pack_propagate(False)
        tk.Label(bar, text="🚲  BiciRed", font=("Courier", 20, "bold"),
                 bg=BG_PANEL, fg=ACCENT_GREEN).pack(side="left", padx=20, pady=10)
        tk.Label(bar, text="Sistema Inteligente de Préstamo de Bicicletas",
                 font=("Courier", 11), bg=BG_PANEL, fg=TEXT_DIM).pack(side="left", padx=4)
        self.lbl_modo = tk.Label(bar, text="● MODO NORMAL",
                                  font=("Courier", 10, "bold"), bg=BG_PANEL, fg=ACCENT_GREEN)
        self.lbl_modo.pack(side="right", padx=20)

    def _build_panel_izq(self, parent):
        panel = tk.Frame(parent, bg=BG_PANEL, width=230)
        panel.pack(side="left", fill="y", padx=(0, 8), pady=4)
        panel.pack_propagate(False)

        self._seccion(panel, "ESTACIONES")
        self.lst_estaciones = tk.Listbox(panel, bg=BG_CARD, fg=TEXT_MAIN,
            selectbackground=ACCENT_BLUE, font=("Courier", 11), bd=0,
            highlightthickness=0, selectforeground=BG_DARK, height=7)
        self.lst_estaciones.pack(fill="x", padx=8, pady=(0, 8))
        self._actualizar_lista()

        self._btn(panel, "➕ Agregar Estación", ACCENT_GREEN, self._modo_agregar_nodo)
        self._btn(panel, "🔗 Agregar Ruta",     ACCENT_BLUE,  self._modo_agregar_arista)
        self._btn(panel, "🗑 Eliminar Selección", ACCENT_PINK, self._eliminar_seleccion)
        self._btn(panel, "📂 Cargar Ejemplo",    ACCENT_GOLD,  self._cargar_ejemplo)

        self._seccion(panel, "ALGORITMOS")

        card_bfs = tk.Frame(panel, bg=BG_CARD, padx=8, pady=8)
        card_bfs.pack(fill="x", padx=8, pady=4)
        tk.Label(card_bfs, text="BFS — Buscar Ruta", font=("Courier", 10, "bold"),
                 bg=BG_CARD, fg=ACCENT_BLUE).pack(anchor="w")
        row = tk.Frame(card_bfs, bg=BG_CARD)
        row.pack(fill="x", pady=4)
        tk.Label(row, text="Origen:", bg=BG_CARD, fg=TEXT_DIM, font=("Courier", 9)).pack(side="left")
        self.cmb_bfs_origen = ttk.Combobox(row, width=5, font=("Courier", 9))
        self.cmb_bfs_origen.pack(side="left", padx=4)
        row2 = tk.Frame(card_bfs, bg=BG_CARD)
        row2.pack(fill="x", pady=2)
        tk.Label(row2, text="Destino:", bg=BG_CARD, fg=TEXT_DIM, font=("Courier", 9)).pack(side="left")
        self.cmb_bfs_destino = ttk.Combobox(row2, width=5, font=("Courier", 9))
        self.cmb_bfs_destino.pack(side="left", padx=4)
        self._btn(card_bfs, "▶ Ejecutar BFS", ACCENT_BLUE, self._ejecutar_bfs)

        card_prim = tk.Frame(panel, bg=BG_CARD, padx=8, pady=8)
        card_prim.pack(fill="x", padx=8, pady=4)
        tk.Label(card_prim, text="PRIM — Red Mínima", font=("Courier", 10, "bold"),
                 bg=BG_CARD, fg=ACCENT_GOLD).pack(anchor="w")
        tk.Label(card_prim, text="Conecta todas las estaciones\ncon el menor costo posible.",
                 font=("Courier", 8), bg=BG_CARD, fg=TEXT_DIM, justify="left").pack(anchor="w", pady=2)
        self._btn(card_prim, "▶ Ejecutar Prim", ACCENT_GOLD, self._ejecutar_prim)
        self._btn(panel, "🔄 Limpiar Vista", TEXT_DIM, self._limpiar_vista)

    def _build_canvas(self, parent):
        frame = tk.Frame(parent, bg=BG_DARK)
        frame.pack(side="left", fill="both", expand=True)
        self.canvas = tk.Canvas(frame, bg=BG_DARK, bd=0, highlightthickness=0, cursor="crosshair")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>",        self._canvas_click)
        self.canvas.bind("<B1-Motion>",       self._canvas_drag)
        self.canvas.bind("<ButtonRelease-1>", self._canvas_release)
        self.canvas.bind("<Button-3>",        self._canvas_click_derecho)

    def _build_panel_der(self, parent):
        panel = tk.Frame(parent, bg=BG_PANEL, width=290)
        panel.pack(side="right", fill="y", padx=(8, 0), pady=4)
        panel.pack_propagate(False)
        self._seccion(panel, "LOG DE RESULTADOS")
        self.txt_log = tk.Text(panel, bg=BG_CARD, fg=TEXT_MAIN, font=("Courier", 9),
                               bd=0, highlightthickness=0, wrap="word", state="disabled", padx=8, pady=8)
        self.txt_log.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.txt_log.tag_config("titulo", foreground=ACCENT_GREEN, font=("Courier", 10, "bold"))
        self.txt_log.tag_config("ok",     foreground=ACCENT_GREEN)
        self.txt_log.tag_config("ruta",   foreground=ACCENT_BLUE)
        self.txt_log.tag_config("costo",  foreground=ACCENT_GOLD)
        self.txt_log.tag_config("error",  foreground=ACCENT_PINK)
        self.txt_log.tag_config("dim",    foreground=TEXT_DIM)
        self._seccion(panel, "LEYENDA")
        for color, texto in [(ACCENT_BLUE, "● Nodo normal"), (ACCENT_GREEN, "● Ruta BFS"),
                             (ACCENT_GOLD, "● Aristas MST (Prim)"), (ACCENT_PINK, "● Inicio/Fin")]:
            tk.Label(panel, text=texto, font=("Courier", 9), bg=BG_PANEL, fg=color).pack(anchor="w", padx=12)

    def _seccion(self, parent, texto):
        tk.Label(parent, text=f"  {texto}  ", font=("Courier", 8, "bold"),
                 bg=BG_PANEL, fg=TEXT_DIM).pack(fill="x", pady=(10, 4))

    def _btn(self, parent, texto, color, comando):
        b = tk.Button(parent, text=texto, font=("Courier", 9, "bold"), bg=BG_CARD, fg=color,
                      activebackground=color, activeforeground=BG_DARK, bd=0, pady=6,
                      cursor="hand2", command=comando, relief="flat")
        b.pack(fill="x", padx=8, pady=2)
        b.bind("<Enter>", lambda e: b.configure(bg=color, fg=BG_DARK))
        b.bind("<Leave>", lambda e: b.configure(bg=BG_CARD, fg=color))
        return b

    def _log(self, texto, tag="paso"):
        self.txt_log.configure(state="normal")
        self.txt_log.insert("end", texto + "\n", tag)
        self.txt_log.see("end")
        self.txt_log.configure(state="disabled")

    def _log_limpiar(self):
        self.txt_log.configure(state="normal")
        self.txt_log.delete("1.0", "end")
        self.txt_log.configure(state="disabled")

    def _set_modo(self, modo):
        self.modo = modo
        colores = {
            "normal":         (ACCENT_GREEN, "● MODO NORMAL"),
            "agregar_nodo":   (ACCENT_GREEN, "✚ AGREGAR ESTACIÓN — clic en canvas"),
            "agregar_arista": (ACCENT_BLUE,  "🔗 AGREGAR RUTA — clic en origen"),
        }
        color, texto = colores.get(modo, (TEXT_DIM, modo))
        self.lbl_modo.configure(fg=color, text=texto)

    def _actualizar_lista(self):
        self.lst_estaciones.delete(0, "end")
        for est in sorted(self.grafo.obtener_estaciones()):
           self.lst_estaciones.insert("end", f"  {est}")
        if hasattr(self, "cmb_bfs_origen"):
           self._actualizar_combos()

    def _actualizar_combos(self):
        opts = sorted(self.grafo.obtener_estaciones())
        self.cmb_bfs_origen["values"]  = opts
        self.cmb_bfs_destino["values"] = opts

    def _dibujar_grafo(self):
        self.canvas.delete("all")
        self._dibujar_aristas()
        self._dibujar_nodos()

    def _dibujar_aristas(self):
        aristas_mst_set = {(min(u, v), max(u, v)) for _, u, v in self.aristas_mst}
        ruta_set = set()
        if len(self.ruta_destacada) > 1:
            for i in range(len(self.ruta_destacada) - 1):
                ruta_set.add((self.ruta_destacada[i], self.ruta_destacada[i + 1]))
                ruta_set.add((self.ruta_destacada[i + 1], self.ruta_destacada[i]))
        dibujadas = set()
        for peso, u, v in self.grafo.obtener_aristas():
            if (u, v) in dibujadas or (v, u) in dibujadas:
                continue
            dibujadas.add((u, v))
            x1, y1 = self.grafo.estaciones[u]["x"], self.grafo.estaciones[u]["y"]
            x2, y2 = self.grafo.estaciones[v]["x"], self.grafo.estaciones[v]["y"]
            par = (min(u, v), max(u, v))
            if (u, v) in ruta_set or (v, u) in ruta_set:
                color, ancho = ACCENT_GREEN, 4
            elif par in aristas_mst_set:
                color, ancho = ACCENT_GOLD, 3
            else:
                color, ancho = EDGE_COLOR, 2
            self.canvas.create_line(x1, y1, x2, y2, fill=color, width=ancho)
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            self.canvas.create_oval(mx-10, my-10, mx+10, my+10, fill=BG_PANEL, outline="")
            self.canvas.create_text(mx, my, text=str(peso), font=("Courier", 9, "bold"), fill=ACCENT_GOLD)

    def _dibujar_nodos(self):
        R = 24
        visitados_set = set(self.visitados_animacion)
        inicio_fin = set()
        if self.ruta_destacada:
            inicio_fin = {self.ruta_destacada[0], self.ruta_destacada[-1]}
        for nombre, info in self.grafo.estaciones.items():
            x, y = info["x"], info["y"]
            if nombre in inicio_fin:
                fill, borde = ACCENT_PINK, ACCENT_PINK
            elif nombre in self.ruta_destacada:
                fill, borde = "#1a3a5c", ACCENT_GREEN
            elif nombre in visitados_set:
                fill, borde = "#2a3a1c", ACCENT_GREEN
            else:
                fill, borde = NODE_COLOR, NODE_BORDER
            self.canvas.create_oval(x-R+3, y-R+3, x+R+3, y+R+3, fill="#0a0d1a", outline="")
            self.canvas.create_oval(x-R, y-R, x+R, y+R, fill=fill, outline=borde, width=2.5,
                                    tags=("nodo", nombre))
            self.canvas.create_text(x, y, text=nombre, font=("Courier", 13, "bold"),
                                    fill=TEXT_MAIN, tags=("nodo", nombre))

    def _nodo_en(self, x, y):
        for nombre, info in self.grafo.estaciones.items():
            if math.sqrt((x - info["x"])**2 + (y - info["y"])**2) <= 26:
                return nombre
        return None

    def _canvas_click(self, event):
        nodo = self._nodo_en(event.x, event.y)
        if self.modo == "agregar_nodo":
            if not nodo:
                self._pedir_nombre_estacion(event.x, event.y)
            self._set_modo("normal")
        elif self.modo == "agregar_arista":
            if nodo:
                if self.arista_origen is None:
                    self.arista_origen = nodo
                    self.lbl_modo.configure(text=f"🔗 ORIGEN: {nodo} — clic en destino", fg=ACCENT_BLUE)
                else:
                    if nodo != self.arista_origen:
                        self._pedir_peso_arista(self.arista_origen, nodo)
                    self.arista_origen = None
                    self._set_modo("normal")
        elif self.modo == "normal" and nodo:
            self.nodo_arrastrado = nodo
            self.nodo_offset = (event.x - self.grafo.estaciones[nodo]["x"],
                                event.y - self.grafo.estaciones[nodo]["y"])

    def _canvas_drag(self, event):
        if self.nodo_arrastrado:
            self.grafo.estaciones[self.nodo_arrastrado]["x"] = event.x - self.nodo_offset[0]
            self.grafo.estaciones[self.nodo_arrastrado]["y"] = event.y - self.nodo_offset[1]
            self._dibujar_grafo()

    def _canvas_release(self, event):
        self.nodo_arrastrado = None

    def _canvas_click_derecho(self, event):
        nodo = self._nodo_en(event.x, event.y)
        if nodo:
            info = self.grafo.estaciones[nodo]
            vecinos = ", ".join([f"{v}({p})" for v, p in self.grafo.obtener_vecinos(nodo)]) or "ninguno"
            messagebox.showinfo(f"Estación {nodo}",
                                f"Nombre: {nodo}\nDescripción: {info.get('descripcion','')}\nVecinos: {vecinos}")

    def _modo_agregar_nodo(self):
        self._set_modo("agregar_nodo")
        self._log("Haz clic en el canvas para colocar la nueva estación.", "dim")

    def _modo_agregar_arista(self):
        if len(self.grafo.obtener_estaciones()) < 2:
            messagebox.showwarning("Advertencia", "Necesitas al menos 2 estaciones.")
            return
        self.arista_origen = None
        self._set_modo("agregar_arista")
        self._log("Haz clic en la estación ORIGEN de la ruta.", "dim")

    def _pedir_nombre_estacion(self, x, y):
        nombre = simpledialog.askstring("Nueva Estación", "Nombre de la estación:")
        if nombre:
            nombre = nombre.strip().upper()
            if self.grafo.agregar_estacion(nombre, x, y, f"Estación {nombre}"):
                self._log(f"✔ Estación '{nombre}' agregada.", "ok")
                self._actualizar_lista()
                self._dibujar_grafo()
            else:
                self._log(f"✗ La estación '{nombre}' ya existe.", "error")

    def _pedir_peso_arista(self, origen, destino):
        peso = simpledialog.askinteger("Nueva Ruta", f"Distancia entre {origen} y {destino}:",
                                       minvalue=1, maxvalue=999)
        if peso is not None:
            if self.grafo.agregar_ruta(origen, destino, peso):
                self._log(f"✔ Ruta {origen}—{destino} (costo {peso}) agregada.", "ok")
                self._dibujar_grafo()
            else:
                self._log(f"✗ La ruta {origen}—{destino} ya existe.", "error")

    def _eliminar_seleccion(self):
        sel = self.lst_estaciones.curselection()
        if not sel:
            messagebox.showinfo("Info", "Selecciona una estación de la lista.")
            return
        nombre = self.lst_estaciones.get(sel[0]).strip()
        if messagebox.askyesno("Eliminar", f"¿Eliminar estación '{nombre}' y sus rutas?"):
            self.grafo.eliminar_estacion(nombre)
            self.ruta_destacada = []
            self.aristas_mst = []
            self._log(f"🗑 Estación '{nombre}' eliminada.", "error")
            self._actualizar_lista()
            self._dibujar_grafo()

    def _cargar_ejemplo(self):
        self.grafo.cargar_ejemplo()
        self.ruta_destacada = []
        self.aristas_mst = []
        self.visitados_animacion = []
        self._log("📂 Grafo de ejemplo cargado.", "ok")
        self._actualizar_lista()
        self._dibujar_grafo()

    def _limpiar_vista(self):
        self.ruta_destacada = []
        self.aristas_mst = []
        self.visitados_animacion = []
        self._dibujar_grafo()
        self._log("🔄 Vista limpiada.", "dim")

    def _ejecutar_bfs(self):
        origen  = self.cmb_bfs_origen.get().strip()
        destino = self.cmb_bfs_destino.get().strip()
        if not origen or not destino:
            messagebox.showwarning("BFS", "Selecciona origen y destino.")
            return
        self._log_limpiar()
        self._log(f"═══ BFS: {origen} → {destino} ═══", "titulo")
        resultado = bfs(self.grafo, origen, destino)
        niveles_info = bfs_nivel(self.grafo, origen)
        self._log(f"\nExploración por niveles desde '{origen}':", "dim")
        for nivel, nodos in niveles_info["niveles"].items():
            self._log(f"  Nivel {nivel}: {' → '.join(nodos)}", "dim")
        self._log(f"\nOrden de visita: {' → '.join(resultado['visitados'])}")
        if resultado["encontrado"]:
            self._log(f"\n✅ Ruta: {' → '.join(resultado['ruta'])}", "ok")
            self._log(f"   Saltos: {resultado['pasos']}  |  Costo: {resultado['costo']}", "costo")
            self.ruta_destacada = resultado["ruta"]
        else:
            self._log(f"\n✗ No existe ruta entre {origen} y {destino}.", "error")
            self.ruta_destacada = []
        self.aristas_mst = []
        self._animar_bfs(resultado["visitados"], resultado.get("ruta", []))

    def _animar_bfs(self, visitados, ruta_final):
        self.visitados_animacion = []
        self.ruta_destacada = []
        self._dibujar_grafo()
        def paso(i):
            if i < len(visitados):
                self.visitados_animacion = visitados[:i+1]
                self._dibujar_grafo()
                self.after(350, lambda: paso(i+1))
            else:
                self.ruta_destacada = ruta_final
                self._dibujar_grafo()
        paso(0)

    def _ejecutar_prim(self):
        if len(self.grafo.obtener_estaciones()) < 2:
            messagebox.showwarning("Prim", "Necesitas al menos 2 estaciones.")
            return
        self._log_limpiar()
        self._log("═══ ALGORITMO DE PRIM ═══", "titulo")
        resultado = prim(self.grafo)
        for paso in resultado["pasos"]:
            tag = "ok" if "✔" in paso else "error" if "✗" in paso else "titulo" if "✅" in paso else "dim"
            self._log(paso, tag)
        self.aristas_mst = resultado["aristas_mst"]
        self.ruta_destacada = []
        self.visitados_animacion = []
        self._animar_prim(resultado["aristas_mst"])

    def _animar_prim(self, aristas):
        self.aristas_mst = []
        self._dibujar_grafo()
        def paso(i):
            if i < len(aristas):
                self.aristas_mst = aristas[:i+1]
                self._dibujar_grafo()
                self.after(500, lambda: paso(i+1))
        paso(0)