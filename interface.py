import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk, ImageDraw
import time
from logique import GraphImage


class AppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Shortest Path Finder - Dijkstra & A*")
        self.root.geometry("1300x950")
        self.root.minsize(1000, 700)

        # ================== MODERN COLOR PALETTE ==================
        # Dark mode with white text
        self.colors = {
            "bg_dark": "#0f0f1a",           # Deep dark background
            "bg_medium": "#1a1a2e",          # Medium dark panels
            "bg_light": "#16213e",           # Lighter panels
            "accent_primary": "#00d4ff",     # Cyan accent
            "accent_secondary": "#7b2cbf",   # Purple accent
            "accent_success": "#00f5a0",     # Green/teal for success
            "accent_danger": "#ff6b6b",      # Coral red for danger
            "accent_warning": "#ffd166",     # Yellow for warnings
            "text_primary": "#ffffff",       # White text
            "text_secondary": "#a0a0b0",     # Gray text
            "text_muted": "#6c6c80",         # Muted text
            "border": "#2a2a4a",             # Subtle borders
            "canvas_bg": "#12121f",          # Canvas background
            "button_hover": "#252545",       # Button hover state
        }

        self.root.config(bg=self.colors["bg_dark"])

        self.graph = None
        self.scale = 15
        self.start_node = None
        self.end_node = None
        self.results_history = []

        # Modern typography
        self.font_title = ("Segoe UI", 18, "bold")
        self.font_heading = ("Segoe UI", 12, "bold")
        self.font_body = ("Segoe UI", 11)
        self.font_small = ("Segoe UI", 10)
        self.font_mono = ("Consolas", 10)

        # Configure ttk styles for modern look
        self.setup_styles()

        # Build the UI
        self.build_header()
        self.build_main_content()
        self.build_results_panel()

        # Variables for canvas display
        self.display_img = None
        self.tk_image = None
        self.path_image = None
        self.canvas_image_id = None
        self.canvas_path_id = None
        self.image_offset = (0, 0)

        # Load default image
        self.load_mona_lisa()

    def setup_styles(self):
        """Configure ttk styles for a modern look."""
        style = ttk.Style()
        style.theme_use("clam")

        # Configure radiobutton style
        style.configure("Modern.TRadiobutton",
                       background=self.colors["bg_medium"],
                       foreground=self.colors["text_primary"],
                       font=self.font_body,
                       focuscolor="",
                       indicatorrelief="flat")
        style.map("Modern.TRadiobutton",
                 background=[("active", self.colors["bg_light"])],
                 foreground=[("active", self.colors["accent_primary"])])

    def create_modern_button(self, parent, text, command, color, width=14, state=tk.NORMAL):
        """Create a modern styled button with hover effects."""
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="#000000",  # Black text for visibility
            font=self.font_body,
            width=width,
            height=2,
            bd=0,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=self.colors["button_hover"],
            activeforeground="#000000",
            state=state,
            highlightthickness=0
        )

        # Hover effects
        original_bg = color

        def on_enter(e):
            if btn["state"] != tk.DISABLED:
                btn.config(bg=self.colors["button_hover"])

        def on_leave(e):
            if btn["state"] != tk.DISABLED:
                btn.config(bg=original_bg)

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

        return btn

    def build_header(self):
        """Build the modern header section."""
        # Main header container with gradient effect (simulated with frame)
        header_frame = tk.Frame(self.root, bg=self.colors["bg_medium"], height=100)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)

        # Add subtle top border accent
        accent_line = tk.Frame(header_frame, bg=self.colors["accent_primary"], height=3)
        accent_line.pack(fill=tk.X, side=tk.TOP)

        # Header content wrapper
        content = tk.Frame(header_frame, bg=self.colors["bg_medium"])
        content.pack(fill=tk.BOTH, expand=True, padx=25, pady=15)

        # Left side - Title and image loader
        left_section = tk.Frame(content, bg=self.colors["bg_medium"])
        left_section.pack(side=tk.LEFT, fill=tk.Y)

        # App title with icon
        title_frame = tk.Frame(left_section, bg=self.colors["bg_medium"])
        title_frame.pack(anchor=tk.W)

        tk.Label(
            title_frame,
            text="PathFinder",
            font=self.font_title,
            bg=self.colors["bg_medium"],
            fg=self.colors["accent_primary"]
        ).pack(side=tk.LEFT)

        # Image loader section
        loader_frame = tk.Frame(left_section, bg=self.colors["bg_medium"])
        loader_frame.pack(anchor=tk.W, pady=(10, 0))

        tk.Label(
            loader_frame,
            text="Image:",
            font=self.font_small,
            bg=self.colors["bg_medium"],
            fg=self.colors["text_secondary"]
        ).pack(side=tk.LEFT, padx=(0, 8))

        self.btn_image = self.create_modern_button(
            loader_frame, "Charger", self.charger_image,
            self.colors["bg_light"], width=12
        )
        self.btn_image.pack(side=tk.LEFT, padx=(0, 10))
        tk.Label(loader_frame, text="Grille WxH:", font=self.font_small,
         bg=self.colors["bg_medium"], fg=self.colors["text_secondary"]).pack(side=tk.LEFT, padx=(10, 2))

        self.combo_grid = ttk.Combobox(loader_frame, width=10, state="readonly")
        self.combo_grid['values'] = ["16x16","32x32", "64x64", "128x128", "256x256"]
        self.combo_grid.current(0)  # default to 16x16
        self.combo_grid.pack(side=tk.LEFT, padx=(2,10))

        self.btn_generate = self.create_modern_button(
            loader_frame, "Générer", self.generer_image, self.colors["accent_primary"], width=10
    )
        self.btn_generate.pack(side=tk.LEFT, padx=(5, 0))
        self.lbl_image = tk.Label(
            loader_frame,
            text="Mona_Lisa.png",
            font=self.font_small,
            bg=self.colors["bg_medium"],
            fg=self.colors["text_muted"]
        )
        self.lbl_image.pack(side=tk.LEFT)

        # Right side - Algorithm controls
        right_section = tk.Frame(content, bg=self.colors["bg_medium"])
        right_section.pack(side=tk.RIGHT, fill=tk.Y)

        # Algorithm selector row
        algo_row = tk.Frame(right_section, bg=self.colors["bg_medium"])
        algo_row.pack(anchor=tk.E)

        tk.Label(
            algo_row,
            text="Algorithme",
            font=self.font_small,
            bg=self.colors["bg_medium"],
            fg=self.colors["text_secondary"]
        ).pack(side=tk.LEFT, padx=(0, 12))

        self.algo_var = tk.StringVar(value="dijkstra")

        # Custom styled radio buttons frame
        radio_frame = tk.Frame(algo_row, bg=self.colors["bg_light"], bd=0)
        radio_frame.pack(side=tk.LEFT, padx=(0, 15))

        self.rb_dijkstra = tk.Radiobutton(
            radio_frame,
            text="Dijkstra",
            variable=self.algo_var,
            value="dijkstra",
            command=self.update_heuristic_state,
            bg=self.colors["bg_light"],
            fg=self.colors["text_primary"],
            selectcolor=self.colors["accent_secondary"],
            font=self.font_body,
            bd=0,
            highlightthickness=0,
            activebackground=self.colors["bg_light"],
            activeforeground=self.colors["accent_primary"],
            cursor="hand2"
        )
        self.rb_dijkstra.pack(side=tk.LEFT, padx=8, pady=6)

        self.rb_astar = tk.Radiobutton(
            radio_frame,
            text="A*",
            variable=self.algo_var,
            value="astar",
            command=self.update_heuristic_state,
            bg=self.colors["bg_light"],
            fg=self.colors["text_primary"],
            selectcolor=self.colors["accent_secondary"],
            font=self.font_body,
            bd=0,
            highlightthickness=0,
            activebackground=self.colors["bg_light"],
            activeforeground=self.colors["accent_primary"],
            cursor="hand2"
        )
        self.rb_astar.pack(side=tk.LEFT, padx=8, pady=6)

        # Heuristic selector (RadioButtons like algorithm selector)
        tk.Label(
            algo_row,
            text="Heuristique",
            font=self.font_small,
            bg=self.colors["bg_medium"],
            fg=self.colors["text_secondary"]
        ).pack(side=tk.LEFT, padx=(0, 8))

        self.heur_var = tk.StringVar(value="manhattan")
        
        # Frame for heuristic radio buttons
        heur_radio_frame = tk.Frame(algo_row, bg=self.colors["bg_light"], bd=0)
        heur_radio_frame.pack(side=tk.LEFT, padx=(0, 15))

        self.rb_manhattan = tk.Radiobutton(
            heur_radio_frame,
            text="Manhattan",
            variable=self.heur_var,
            value="manhattan",
            bg=self.colors["bg_light"],
            fg=self.colors["text_primary"],
            selectcolor=self.colors["accent_secondary"],
            font=self.font_body,
            bd=0,
            highlightthickness=0,
            activebackground=self.colors["bg_light"],
            activeforeground=self.colors["accent_primary"],
            cursor="hand2"
        )
        self.rb_manhattan.pack(side=tk.LEFT, padx=8, pady=6)

        self.rb_euclidienne = tk.Radiobutton(
            heur_radio_frame,
            text="Euclidienne",
            variable=self.heur_var,
            value="euclidienne",
            bg=self.colors["bg_light"],
            fg=self.colors["text_primary"],
            selectcolor=self.colors["accent_secondary"],
            font=self.font_body,
            bd=0,
            highlightthickness=0,
            activebackground=self.colors["bg_light"],
            activeforeground=self.colors["accent_primary"],
            cursor="hand2"
        )
        self.rb_euclidienne.pack(side=tk.LEFT, padx=8, pady=6)

        # Initially disable heuristic options since Dijkstra is default
        self.root.after(100, self.update_heuristic_state)

        # Action buttons row
        actions_row = tk.Frame(right_section, bg=self.colors["bg_medium"])
        actions_row.pack(anchor=tk.E, pady=(12, 0))

        self.btn_calculer = self.create_modern_button(
            actions_row, "CALCULER", self.lancer_algo_manuel,
            self.colors["accent_success"], width=14, state=tk.DISABLED
        )
        self.btn_calculer.pack(side=tk.LEFT, padx=(0, 8))

        self.btn_reset = self.create_modern_button(
            actions_row, "REINITIALISER", self.reset_points,
            self.colors["accent_danger"], width=14, state=tk.DISABLED
        )
        self.btn_reset.pack(side=tk.LEFT)

    def build_main_content(self):
        """Build the main canvas section."""
        # Main container
        main_container = tk.Frame(self.root, bg=self.colors["bg_dark"])
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # PanedWindow for resizable sections
        self.paned_main = tk.PanedWindow(
            main_container,
            orient=tk.VERTICAL,
            bg=self.colors["bg_dark"],
            sashwidth=8,
            sashrelief=tk.FLAT,
            bd=0
        )
        self.paned_main.pack(fill=tk.BOTH, expand=True)

        # Canvas section
        canvas_section = tk.Frame(self.paned_main, bg=self.colors["bg_dark"])
        self.paned_main.add(canvas_section)

        # Canvas with modern border
        canvas_outer = tk.Frame(
            canvas_section,
            bg=self.colors["border"],
            bd=0
        )
        canvas_outer.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

        canvas_inner = tk.Frame(canvas_outer, bg=self.colors["canvas_bg"], bd=0)
        canvas_inner.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)

        # Instructions label
        self.lbl_instructions = tk.Label(
            canvas_inner,
            text="Cliquez pour definir le point de depart (vert), puis le point d'arrivee (rouge)",
            font=self.font_small,
            bg=self.colors["canvas_bg"],
            fg=self.colors["text_muted"]
        )
        self.lbl_instructions.pack(pady=8)

        self.canvas = tk.Canvas(
            canvas_inner,
            bg=self.colors["canvas_bg"],
            cursor="crosshair",
            highlightthickness=0,
            bd=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        self.canvas.bind("<Button-1>", self.clic_souris)
        self.canvas.bind("<Configure>", self.on_canvas_configure)

    def build_results_panel(self):
        """Build the results panel with modern styling."""
        # Results section
        self.frame_results = tk.Frame(
            self.paned_main,
            bg=self.colors["bg_medium"],
            height=200
        )
        self.frame_results.pack_propagate(False)
        self.paned_main.add(self.frame_results)

        # Results header
        header = tk.Frame(self.frame_results, bg=self.colors["bg_medium"])
        header.pack(fill=tk.X, padx=15, pady=(12, 8))

        tk.Label(
            header,
            text="Resultats",
            font=self.font_heading,
            bg=self.colors["bg_medium"],
            fg=self.colors["text_primary"]
        ).pack(side=tk.LEFT)

        # Stats summary (will be updated)
        self.lbl_stats = tk.Label(
            header,
            text="",
            font=self.font_small,
            bg=self.colors["bg_medium"],
            fg=self.colors["text_muted"]
        )
        self.lbl_stats.pack(side=tk.RIGHT)

        # Results text area with scrollbar
        txt_container = tk.Frame(self.frame_results, bg=self.colors["bg_light"])
        txt_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        self.scrollbar = tk.Scrollbar(txt_container, bg=self.colors["bg_medium"],
                                       troughcolor=self.colors["bg_dark"], bd=0)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.txt_results = tk.Text(
            txt_container,
            bg=self.colors["bg_light"],
            fg=self.colors["text_primary"],
            font=self.font_mono,
            wrap=tk.NONE,
            yscrollcommand=self.scrollbar.set,
            insertbackground=self.colors["accent_primary"],
            selectbackground=self.colors["accent_secondary"],
            selectforeground=self.colors["text_primary"],
            bd=0,
            padx=12,
            pady=8,
            highlightthickness=0
        )
        self.txt_results.pack(fill=tk.BOTH, expand=True)
        self.txt_results.config(state=tk.DISABLED)
        self.scrollbar.config(command=self.txt_results.yview)

        # Set initial results panel height
        self.root.after(100, lambda: self.frame_results.config(height=max(150, self.root.winfo_height() // 3)))

    # =====================================================
    # LOGIC METHODS (mostly unchanged)
    # =====================================================

    def update_heuristic_state(self):
        """Enable/disable heuristic options based on selected algorithm."""
        if self.algo_var.get() == "dijkstra":
            # Disable heuristic options for Dijkstra
            self.rb_manhattan.config(state=tk.DISABLED, fg=self.colors["text_muted"])
            self.rb_euclidienne.config(state=tk.DISABLED, fg=self.colors["text_muted"])
        else:
            # Enable heuristic options for A*
            self.rb_manhattan.config(state=tk.NORMAL, fg=self.colors["text_primary"])
            self.rb_euclidienne.config(state=tk.NORMAL, fg=self.colors["text_primary"])

    def load_mona_lisa(self):
        fichiers = ["Mona_Lisa.png", "mona_lisa.jpg", "image.jpg"]
        for f in fichiers:
            try:
                self.load_graph(f)
                self.lbl_image.config(text=f"image {f}")
                return
            except:
                pass

        img = Image.new("RGB", (16, 16), "white")
        img.save("default_image.png")
        self.load_graph("default_image.png")
        self.lbl_image.config(text="Image par défaut")

    def charger_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Images", "*.jpg *.png *.jpeg *.bmp")]
        )
        if path:
            self.load_graph(path)
            filename = path.split("/")[-1]
            self.lbl_image.config(text=f"{filename}")

    def load_graph(self, path):
        self.graph = GraphImage(path)
        self.display_img = self.graph.calcul_image.resize(
            (self.graph.width * self.scale,
             self.graph.height * self.scale),
            Image.NEAREST
        )
        self.update_canvas_images()

        self.start_node = None
        self.end_node = None
        self.btn_calculer.config(state=tk.DISABLED, bg=self.colors["text_muted"])
        self.btn_reset.config(state=tk.DISABLED, bg=self.colors["text_muted"])

    def update_canvas_images(self):
        if self.display_img is None:
            return

        self.tk_image = ImageTk.PhotoImage(self.display_img)

        cw = max(1, self.canvas.winfo_width())
        ch = max(1, self.canvas.winfo_height())
        iw = self.display_img.width
        ih = self.display_img.height
        cx = cw // 2
        cy = ch // 2
        self.image_offset = (cx - iw // 2, cy - ih // 2)

        self.canvas.delete("bg")
        self.canvas.delete("path")
        self.canvas.delete("point")

        self.canvas_image_id = self.canvas.create_image(
            cx, cy, anchor=tk.CENTER, image=self.tk_image, tags="bg"
        )

        if self.path_image is not None and self.canvas_path_id:
            self.canvas_path_id = self.canvas.create_image(
                cx, cy, anchor=tk.CENTER, image=self.path_image, tags="path"
            )

        if self.start_node:
            self.dessiner_point(self.start_node[0], self.start_node[1], self.colors["accent_success"])
        if self.end_node:
            self.dessiner_point(self.end_node[0], self.end_node[1], self.colors["accent_danger"])

    def on_canvas_configure(self, event):
        self.update_canvas_images()

    def clic_souris(self, event):
        if not self.graph:
            return

        ox, oy = self.image_offset
        gx = int((event.x - ox) // self.scale)
        gy = int((event.y - oy) // self.scale)

        if not (0 <= gx < self.graph.width and 0 <= gy < self.graph.height):
            return

        if self.start_node is None:
            self.start_node = (gx, gy)
            self.dessiner_point(gx, gy, self.colors["accent_success"])
            self.btn_reset.config(state=tk.NORMAL, bg=self.colors["accent_danger"])
            return

        if self.end_node is None:
            self.end_node = (gx, gy)
            self.dessiner_point(gx, gy, self.colors["accent_danger"])
            self.btn_calculer.config(state=tk.NORMAL, bg=self.colors["accent_success"])
            self.btn_reset.config(state=tk.NORMAL, bg=self.colors["accent_danger"])
            return

        self.canvas.delete("path")
        self.canvas.delete("point")
        self.start_node = (gx, gy)
        self.end_node = None
        self.dessiner_point(gx, gy, self.colors["accent_success"])
        self.btn_calculer.config(state=tk.DISABLED, bg=self.colors["text_muted"])
        self.btn_reset.config(state=tk.NORMAL, bg=self.colors["accent_danger"])

    def reset_points(self):
        self.start_node = None
        self.end_node = None
        self.canvas.delete("path")
        self.canvas.delete("point")
        self.btn_calculer.config(state=tk.DISABLED, bg=self.colors["text_muted"])
        self.btn_reset.config(state=tk.DISABLED, bg=self.colors["text_muted"])

    def lancer_algo_manuel(self):
        if not self.start_node or not self.end_node:
            return
        self.lancer_algo()

    def lancer_algo(self):
        t0 = time.time()
        heur_choice = None
        if self.algo_var.get() == "dijkstra":
            chemin, cout, visites = self.graph.dijkstra(self.start_node, self.end_node)
            algo = "Dijkstra"
        else:
            heur = getattr(self, "heur_var", None)
            heur_choice = heur.get() if heur is not None else "manhattan"
            chemin, cout, visites = self.graph.a_star(self.start_node, self.end_node, heur=heur_choice)
            algo = "A*"

        temps = (time.time() - t0) * 1000

        self.dessiner_chemin(chemin)

        algo_display = f"{algo}"
        if algo == "A*" and heur_choice:
            algo_display = f"A* ({heur_choice})"

        result_text = (
            f"| {algo_display:22} | Depart: {str(self.start_node):10} | "
            f"Arrivee: {str(self.end_node):10} | Temps: {temps:7.2f}ms | "
            f"Cout: {cout:8.2f} | Dimension: {self.graph.width}x{self.graph.height} | "
            f"Pixels: {len(chemin):4} | Visites: {visites}"

        )

        self.results_history.append(result_text)
        self.lbl_stats.config(text=f"Total: {len(self.results_history)} calculs")
        self.append_results_text()

    def dessiner_point(self, x, y, couleur):
        s = self.scale
        ox, oy = self.image_offset
        # Draw a modern circular point with glow effect
        padding = 2
        self.canvas.create_oval(
            ox + x * s - padding, oy + y * s - padding,
            ox + x * s + s + padding, oy + y * s + s + padding,
            fill="", outline=couleur, width=3, tags="point"
        )
        self.canvas.create_oval(
            ox + x * s, oy + y * s,
            ox + x * s + s, oy + y * s + s,
            fill=couleur, outline="white", width=2, tags="point"
        )

    def dessiner_chemin(self, chemin):
        if not self.display_img:
            return

        iw = self.display_img.width
        ih = self.display_img.height
        img = Image.new("RGBA", (iw, ih), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        path_color = (255, 215, 0, 220)  # golden yellow with transparency

        for x, y in chemin:
            if (x, y) not in [self.start_node, self.end_node]:
                # rectangle must be at least 1x1
                x0 = x * self.scale
                y0 = y * self.scale
                x1 = max(x0 + 1, x * self.scale + self.scale)
                y1 = max(y0 + 1, y * self.scale + self.scale)
                draw.rectangle([x0, y0, x1, y1], fill=path_color)

        self.path_image = ImageTk.PhotoImage(img)

        cx = self.canvas.winfo_width() // 2
        cy = self.canvas.winfo_height() // 2

        self.canvas.delete("path")
        self.canvas_path_id = self.canvas.create_image(
            cx, cy, anchor=tk.CENTER, image=self.path_image, tags="path"
        )


    def append_results_text(self):
        all_results = "\n".join(self.results_history[-50:])
        self.txt_results.config(state=tk.NORMAL)
        self.txt_results.delete("1.0", tk.END)
        self.txt_results.insert(tk.END, all_results)
        self.txt_results.config(state=tk.DISABLED)
        self.txt_results.see(tk.END)
    def generer_image(self):
        if not self.graph:
            messagebox.showwarning("Attention", "Chargez d'abord une image !")
            return

        try:
            taille = self.combo_grid.get()
            w, h = map(int, taille.split('x'))
        except Exception:
            messagebox.showerror("Erreur", "Sélection invalide")
            return

        # Recharge l'image dans GraphImage avec nouvelle taille
        self.graph = GraphImage(self.graph.original_image, width=w, height=h)

        # Ajuste automatiquement scale pour que l'image reste lisible
        self.scale = max(1, 256 // max(self.graph.width, self.graph.height))
        self.load_graph_from_graph()

    def load_graph_from_graph(self):
        self.display_img = self.graph.calcul_image.resize(
            (self.graph.width * self.scale,
            self.graph.height * self.scale),
            Image.NEAREST
        )
        self.update_canvas_images()
        self.start_node = None
        self.end_node = None
        self.btn_calculer.config(state=tk.DISABLED, bg=self.colors["text_muted"])
        self.btn_reset.config(state=tk.DISABLED, bg=self.colors["text_muted"])



if __name__ == "__main__":
    root = tk.Tk()
    app = AppGUI(root)
    root.mainloop()
