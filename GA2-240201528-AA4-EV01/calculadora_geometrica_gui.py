import math
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable, Dict, List, Tuple

from calculadora_geometrica import (
    calcular_cilindro,
    calcular_circulo,
    calcular_cono,
    calcular_corazon,
    calcular_cuadrado,
    calcular_cubo,
    calcular_esfera,
    calcular_estrella,
    calcular_ovalo,
    calcular_piramide,
    calcular_piramide_irregular,
    calcular_poliedro_regular,
    calcular_poliedro_irregular,
    calcular_poligono_regular,
    calcular_prisma,
    calcular_prisma_irregular,
    calcular_rectangulo,
    calcular_rombo,
    calcular_romboide,
    calcular_semicirculo,
    calcular_solido_compuesto,
    calcular_solido_irregular,
    calcular_trapecio,
    calcular_triangulo,
)


FIGURAS_CONFIG: Dict[str, Dict] = {
    "Cuadrado": {
        "categoria": "Figuras Planas",
        "key": "cuadrado",
        "campos": [("lado", "Lado (l)", "5")],
        "formulas": "Perímetro: P = 4 · l\nÁrea: A = l²",
    },
    "Rectángulo": {
        "categoria": "Figuras Planas",
        "key": "rectangulo",
        "campos": [("base", "Base (b)", "8"), ("altura", "Altura (h)", "4")],
        "formulas": "Perímetro: P = 2 · (b + h)\nÁrea: A = b · h",
    },
    "Triángulo": {
        "categoria": "Figuras Planas",
        "key": "triangulo",
        "campos": [
            ("base", "Base (b)", "6"),
            ("altura", "Altura (h)", "4"),
            ("l1", "Lado 1 (l1)", "5"),
            ("l2", "Lado 2 (l2)", "5"),
        ],
        "formulas": "Perímetro: P = b + l₁ + l₂\nÁrea: A = (b · h) / 2",
    },
    "Círculo": {
        "categoria": "Figuras Planas",
        "key": "circulo",
        "campos": [("radio", "Radio (r)", "5")],
        "formulas": "Perímetro (Circunferencia): P = 2 · π · r\nÁrea: A = π · r²",
    },
    "Rombo": {
        "categoria": "Figuras Planas",
        "key": "rombo",
        "campos": [
            ("lado", "Lado (l)", "5"),
            ("d_mayor", "Diagonal mayor (D)", "8"),
            ("d_menor", "Diagonal menor (d)", "6"),
        ],
        "formulas": "Perímetro: P = 4 · l\nÁrea: A = (D · d) / 2",
    },
    "Trapecio": {
        "categoria": "Figuras Planas",
        "key": "trapecio",
        "campos": [
            ("b_mayor", "Base mayor (B)", "10"),
            ("b_menor", "Base menor (b)", "6"),
            ("altura", "Altura (h)", "4"),
            ("l1", "Lado lateral 1 (l1)", "4.5"),
            ("l2", "Lado lateral 2 (l2)", "4.5"),
        ],
        "formulas": "Perímetro: P = B + b + l₁ + l₂\nÁrea: A = ((B + b) · h) / 2",
    },
    "Romboide": {
        "categoria": "Figuras Planas",
        "key": "romboide",
        "campos": [
            ("base", "Base (b)", "8"),
            ("altura", "Altura (h)", "4"),
            ("lado", "Lado oblicuo (a)", "5"),
        ],
        "formulas": "Perímetro: P = 2 · (b + a)\nÁrea: A = b · h",
    },
    "Pentágono": {
        "categoria": "Figuras Planas",
        "key": "pentagono",
        "campos": [("lado", "Lado (l)", "6")],
        "formulas": "Perímetro: P = 5 · l\nApotema: ap = l / (2·tan(π/5))\nÁrea: A = (P · ap) / 2",
    },
    "Hexágono": {
        "categoria": "Figuras Planas",
        "key": "hexagono",
        "campos": [("lado", "Lado (l)", "6")],
        "formulas": "Perímetro: P = 6 · l\nApotema: ap = l / (2·tan(π/6))\nÁrea: A = (P · ap) / 2",
    },
    "Heptágono": {
        "categoria": "Figuras Planas",
        "key": "heptagono",
        "campos": [("lado", "Lado (l)", "6")],
        "formulas": "Perímetro: P = 7 · l\nApotema: ap = l / (2·tan(π/7))\nÁrea: A = (P · ap) / 2",
    },
    "Semicírculo": {
        "categoria": "Figuras Planas",
        "key": "semicirculo",
        "campos": [("radio", "Radio (r)", "5")],
        "formulas": "Perímetro: P = r · (π + 2)\nÁrea: A = (π · r²) / 2",
    },
    "Óvalo (Elipse)": {
        "categoria": "Figuras Planas",
        "key": "ovalo",
        "campos": [("a", "Semieje mayor (a)", "7"), ("b", "Semieje menor (b)", "4")],
        "formulas": "Perímetro: P ≈ Ramanujan(a, b)\nÁrea: A = π · a · b",
    },
    "Corazón": {
        "categoria": "Figuras Planas",
        "key": "corazon",
        "campos": [("radio", "Radio de lóbulo (r)", "4")],
        "formulas": "Modelo: 2 semicírculos + cuadrado rotado (lado 2r)\nPerímetro: P = 2·r·(π + 2)\nÁrea: A = r²·(π + 4)",
    },
    "Estrella de 5 puntas": {
        "categoria": "Figuras Planas",
        "key": "estrella5",
        "campos": [("r_ext", "Radio exterior (R)", "10"), ("r_int", "Radio interior (r)", "4")],
        "formulas": "Perímetro: P = 10 · √(R² + r² - 2Rr·cos(π/5))\nÁrea: A = 5 · R · r · sen(π/5)",
    },
    "Estrella de 6 puntas": {
        "categoria": "Figuras Planas",
        "key": "estrella6",
        "campos": [("r_ext", "Radio exterior (R)", "10"), ("r_int", "Radio interior (r)", "5")],
        "formulas": "Perímetro: P = 12 · √(R² + r² - 2Rr·cos(π/6))\nÁrea: A = 6 · R · r · sen(π/6) = 3·R·r",
    },
    "Cubo": {
        "categoria": "Sólidos Regulares",
        "key": "cubo",
        "campos": [("arista", "Arista (a)", "4")],
        "formulas": "Volumen: V = a³\nÁrea superficial: As = 6 · a²",
    },
    "Prisma Rectangular": {
        "categoria": "Sólidos Regulares",
        "key": "prisma",
        "campos": [
            ("largo", "Largo (l)", "8"),
            ("ancho", "Ancho (a)", "5"),
            ("altura", "Altura (h)", "4"),
        ],
        "formulas": "Volumen: V = l · a · h\nÁrea superficial: As = 2·(l·a + l·h + a·h)",
    },
    "Cilindro": {
        "categoria": "Sólidos Regulares",
        "key": "cilindro",
        "campos": [("radio", "Radio (r)", "3"), ("altura", "Altura (h)", "7")],
        "formulas": "Volumen: V = π · r² · h\nÁrea superficial: As = 2 · π · r · (r + h)",
    },
    "Esfera": {
        "categoria": "Sólidos Regulares",
        "key": "esfera",
        "campos": [("radio", "Radio (r)", "4")],
        "formulas": "Volumen: V = (4/3) · π · r³\nÁrea superficial: As = 4 · π · r²",
    },
    "Cono": {
        "categoria": "Sólidos Regulares",
        "key": "cono",
        "campos": [("radio", "Radio (r)", "3"), ("altura", "Altura (h)", "6")],
        "formulas": "Volumen: V = (π · r² · h) / 3\nÁrea superficial: As = π · r · (r + g), g = √(r² + h²)",
    },
    "Pirámide Rectangular": {
        "categoria": "Sólidos Regulares",
        "key": "piramide",
        "campos": [
            ("largo", "Largo base (l)", "6"),
            ("ancho", "Ancho base (a)", "4"),
            ("altura", "Altura (h)", "7"),
        ],
        "formulas": "Volumen: V = (l · a · h) / 3\nÁrea superficial: As = Ab + Al",
    },
    "Tetraedro Regular": {
        "categoria": "Sólidos Regulares",
        "key": "tetraedro",
        "campos": [("arista", "Arista (a)", "5")],
        "formulas": "Volumen: V = (√2 / 12) · a³\nÁrea superficial: As = √3 · a²",
    },
    "Octaedro Regular": {
        "categoria": "Sólidos Regulares",
        "key": "octaedro",
        "campos": [("arista", "Arista (a)", "5")],
        "formulas": "Volumen: V = (√2 / 3) · a³\nÁrea superficial: As = 2√3 · a²",
    },
    "Dodecaedro Regular": {
        "categoria": "Sólidos Regulares",
        "key": "dodecaedro",
        "campos": [("arista", "Arista (a)", "4")],
        "formulas": "Volumen: V = ((15 + 7√5) / 4) · a³\nÁrea superficial: As = 3√(25 + 10√5) · a²",
    },
    "Icosaedro Regular": {
        "categoria": "Sólidos Regulares",
        "key": "icosaedro",
        "campos": [("arista", "Arista (a)", "4")],
        "formulas": "Volumen: V = (5(3 + √5) / 12) · a³\nÁrea superficial: As = 5√3 · a²",
    },
    "Sólido Irregular (Arquímedes)": {
        "categoria": "Sólido Irregular",
        "key": "irregular",
        "campos": [
            ("vi", "Volumen inicial Vi (mL / cm³)", "100"),
            ("vf", "Volumen final Vf (mL / cm³)", "145"),
        ],
        "formulas": "Principio de Arquímedes (Desplazamiento de agua):\nV_sólido = Vf - Vi",
    },
    "Prisma Irregular": {
        "categoria": "Sólido Irregular",
        "key": "prisma_irregular",
        "campos": [("ab", "Área base irregular (Ab)", "24"), ("h", "Altura (h)", "8")],
        "formulas": "Volumen: V = Ab · h",
    },
    "Pirámide Irregular": {
        "categoria": "Sólido Irregular",
        "key": "piramide_irregular",
        "campos": [("ab", "Área base irregular (Ab)", "24"), ("h", "Altura (h)", "9")],
        "formulas": "Volumen: V = (Ab · h) / 3",
    },
    "Sólido Compuesto": {
        "categoria": "Sólido Irregular",
        "key": "solido_compuesto",
        "campos": [
            ("v1", "Volumen componente 1 (V1)", "120"),
            ("v2", "Volumen componente 2 (V2)", "45"),
            ("v_hueco", "Volumen huecos/recortes (Vh)", "15"),
        ],
        "formulas": "Descomposición aditiva/sustractiva:\nV_total = V1 + V2 - Vh",
    },
    "Poliedro Irregular": {
        "categoria": "Sólido Irregular",
        "key": "poliedro_irregular",
        "campos": [
            ("a1", "Área sección inferior (A1)", "30"),
            ("am", "Área sección media (Am)", "20"),
            ("a2", "Área sección superior (A2)", "12"),
            ("h", "Altura total (h)", "6"),
        ],
        "formulas": "Fórmula del Prismatoide (secciones):\nV = (h / 6) · (A1 + 4·Am + A2)",
    },
}


class CalculadoraGeometricaApp(tk.Tk):
    """Aplicación gráfica para cálculo de áreas, perímetros y volúmenes (GA2-240201528-AA4-EV01)."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Calculadora Geométrica — GA2-240201528-AA4-EV01")
        self.geometry("1040x680")
        self.minsize(920, 620)
        self.configure(bg="#F1F5F9")

        self.entries: Dict[str, tk.Entry] = {}
        self.current_figura = tk.StringVar(value="Cuadrado")
        self.current_categoria = tk.StringVar(value="Figuras Planas")

        self._build_ui()
        self._on_categoria_change()

    def _build_ui(self) -> None:
        header = tk.Frame(self, bg="#0F172A", height=64)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Algoritmo para el Cálculo de Áreas, Perímetros y Volúmenes",
            bg="#0F172A",
            fg="#FFFFFF",
            font=("Segoe UI", 14, "bold"),
        ).pack(side="left", padx=20, pady=12)

        tk.Label(
            header,
            text="GA2-240201528-AA4-EV01 | SENA",
            bg="#0F172A",
            fg="#93C5FD",
            font=("Segoe UI", 10, "bold"),
        ).pack(side="right", padx=20)

        body = tk.Frame(self, bg="#F1F5F9")
        body.pack(fill="both", expand=True, padx=16, pady=16)

        # Panel izquierdo: Selección, parámetros y resultados
        left = tk.Frame(body, bg="#FFFFFF", bd=1, relief="solid")
        left.pack(side="left", fill="both", expand=False, padx=(0, 12))
        left.configure(width=430)
        left.pack_propagate(False)

        sel_frame = tk.Frame(left, bg="#FFFFFF", padx=16, pady=14)
        sel_frame.pack(fill="x")

        tk.Label(
            sel_frame, text="1. Categoría", bg="#FFFFFF", fg="#334155", font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")
        cat_combo = ttk.Combobox(
            sel_frame,
            textvariable=self.current_categoria,
            values=["Figuras Planas", "Sólidos Regulares", "Sólido Irregular"],
            state="readonly",
            font=("Segoe UI", 10),
        )
        cat_combo.pack(fill="x", pady=(4, 10))
        cat_combo.bind("<<ComboboxSelected>>", lambda _e: self._on_categoria_change())

        tk.Label(
            sel_frame, text="2. Figura / Método", bg="#FFFFFF", fg="#334155", font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")
        self.fig_combo = ttk.Combobox(
            sel_frame,
            textvariable=self.current_figura,
            state="readonly",
            font=("Segoe UI", 10),
        )
        self.fig_combo.pack(fill="x", pady=(4, 6))
        self.fig_combo.bind("<<ComboboxSelected>>", lambda _e: self._on_figura_change())

        ttk.Separator(left, orient="horizontal").pack(fill="x", padx=16)

        self.params_frame = tk.Frame(left, bg="#FFFFFF", padx=16, pady=12)
        self.params_frame.pack(fill="x")

        btn = tk.Button(
            left,
            text="Calcular y Graficar",
            command=self._calcular,
            bg="#2563EB",
            fg="#FFFFFF",
            activebackground="#1D4ED8",
            activeforeground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            cursor="hand2",
            pady=9,
        )
        btn.pack(fill="x", padx=16, pady=(4, 12))

        ttk.Separator(left, orient="horizontal").pack(fill="x", padx=16)

        res_container = tk.Frame(left, bg="#FFFFFF", padx=16, pady=12)
        res_container.pack(fill="both", expand=True)

        tk.Label(
            res_container,
            text="Fórmulas y Traza del Algoritmo",
            bg="#FFFFFF",
            fg="#334155",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")

        self.result_text = tk.Text(
            res_container,
            height=11,
            bg="#F8FAFC",
            fg="#0F172A",
            font=("Consolas", 10),
            relief="flat",
            bd=1,
            padx=10,
            pady=8,
            wrap="word",
        )
        self.result_text.pack(fill="both", expand=True, pady=(6, 0))
        self.result_text.configure(state="disabled")

        # Panel derecho: Gráfica vectorial dinámica
        right = tk.Frame(body, bg="#FFFFFF", bd=1, relief="solid")
        right.pack(side="right", fill="both", expand=True)

        self.canvas_title = tk.Label(
            right,
            text="Representación Gráfica",
            bg="#FFFFFF",
            fg="#0F172A",
            font=("Segoe UI", 12, "bold"),
            pady=12,
        )
        self.canvas_title.pack(fill="x")

        self.canvas = tk.Canvas(right, bg="#F8FAFC", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        self.canvas.bind("<Configure>", lambda _e: self._redraw_last())
        self._last_values: Dict[str, float] = {}

    def _on_categoria_change(self) -> None:
        cat = self.current_categoria.get()
        figuras = [k for k, v in FIGURAS_CONFIG.items() if v["categoria"] == cat]
        self.fig_combo["values"] = figuras
        if figuras:
            self.current_figura.set(figuras[0])
            self._on_figura_change()

    def _on_figura_change(self) -> None:
        for widget in self.params_frame.winfo_children():
            widget.destroy()
        self.entries.clear()

        fig_name = self.current_figura.get()
        cfg = FIGURAS_CONFIG[fig_name]

        tk.Label(
            self.params_frame,
            text="3. Parámetros de Entrada",
            bg="#FFFFFF",
            fg="#334155",
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", pady=(0, 6))

        for field_key, label_text, default_val in cfg["campos"]:
            row = tk.Frame(self.params_frame, bg="#FFFFFF")
            row.pack(fill="x", pady=3)
            tk.Label(
                row, text=label_text, bg="#FFFFFF", fg="#475569", font=("Segoe UI", 10), width=26, anchor="w"
            ).pack(side="left")
            entry = tk.Entry(row, font=("Segoe UI", 10), bg="#F8FAFC", relief="solid", bd=1)
            entry.insert(0, default_val)
            entry.pack(side="right", fill="x", expand=True, ipady=2)
            self.entries[field_key] = entry

        self._calcular(silent=True)

    def _parse_inputs(self, fig_name: str) -> Dict[str, float]:
        cfg = FIGURAS_CONFIG[fig_name]
        values: Dict[str, float] = {}
        non_negative_keys = {"vi", "vf", "v2", "v_hueco", "a1", "a2"}
        for field_key, label_text, _ in cfg["campos"]:
            raw = self.entries[field_key].get().strip().replace(",", ".")
            try:
                val = float(raw)
            except ValueError as exc:
                raise ValueError(f"'{label_text}' debe ser un número válido.") from exc
            if field_key in non_negative_keys:
                if val < 0:
                    raise ValueError(f"'{label_text}' no puede ser negativo.")
            elif val <= 0:
                raise ValueError(f"'{label_text}' debe ser mayor que 0.")
            values[field_key] = val
        return values

    def _calcular(self, silent: bool = False) -> None:
        fig_name = self.current_figura.get()
        cfg = FIGURAS_CONFIG[fig_name]
        try:
            vals = self._parse_inputs(fig_name)
            res_lines = self._ejecutar_algoritmo(cfg["key"], vals)
        except ValueError as err:
            if not silent:
                messagebox.showerror("Error de validación", str(err))
            return

        self._last_values = vals
        self.canvas_title.configure(text=f"Gráfica: {fig_name}")

        output = (
            f"[Fórmulas]\n{cfg['formulas']}\n\n"
            f"[Resultados]\n" + "\n".join(res_lines)
        )
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", output)
        self.result_text.configure(state="disabled")

        self._draw_shape(cfg["key"], vals)

    def _ejecutar_algoritmo(self, key: str, v: Dict[str, float]) -> List[str]:
        if key == "cuadrado":
            r = calcular_cuadrado(v["lado"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "rectangulo":
            r = calcular_rectangulo(v["base"], v["altura"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "triangulo":
            r = calcular_triangulo(v["base"], v["altura"], v["l1"], v["l2"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "circulo":
            r = calcular_circulo(v["radio"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "rombo":
            r = calcular_rombo(v["lado"], v["d_mayor"], v["d_menor"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "trapecio":
            r = calcular_trapecio(v["b_mayor"], v["b_menor"], v["altura"], v["l1"], v["l2"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "romboide":
            r = calcular_romboide(v["base"], v["altura"], v["lado"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key in ("pentagono", "hexagono", "heptagono"):
            lados_map = {"pentagono": 5, "hexagono": 6, "heptagono": 7}
            r = calcular_poligono_regular(lados_map[key], v["lado"])
            return [
                f"Perímetro = {r['perimetro']:.4f} u",
                f"Apotema   = {r['apotema']:.4f} u",
                f"Área      = {r['area']:.4f} u²",
            ]
        if key == "semicirculo":
            r = calcular_semicirculo(v["radio"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "ovalo":
            r = calcular_ovalo(v["a"], v["b"])
            return [f"Perímetro ≈ {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "corazon":
            r = calcular_corazon(v["radio"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key in ("estrella5", "estrella6"):
            n_p = 5 if key == "estrella5" else 6
            r = calcular_estrella(n_p, v["r_ext"], v["r_int"])
            return [f"Perímetro = {r['perimetro']:.4f} u", f"Área      = {r['area']:.4f} u²"]
        if key == "cubo":
            r = calcular_cubo(v["arista"])
            return [f"Volumen          = {r['volumen']:.4f} u³", f"Área superficial = {r['area_superficial']:.4f} u²"]
        if key == "prisma":
            r = calcular_prisma(v["largo"], v["ancho"], v["altura"])
            return [f"Volumen          = {r['volumen']:.4f} u³", f"Área superficial = {r['area_superficial']:.4f} u²"]
        if key == "cilindro":
            r = calcular_cilindro(v["radio"], v["altura"])
            return [f"Volumen          = {r['volumen']:.4f} u³", f"Área superficial = {r['area_superficial']:.4f} u²"]
        if key == "esfera":
            r = calcular_esfera(v["radio"])
            return [f"Volumen          = {r['volumen']:.4f} u³", f"Área superficial = {r['area_superficial']:.4f} u²"]
        if key == "cono":
            r = calcular_cono(v["radio"], v["altura"])
            return [f"Volumen          = {r['volumen']:.4f} u³", f"Área superficial = {r['area_superficial']:.4f} u²"]
        if key == "piramide":
            r = calcular_piramide(v["largo"], v["ancho"], v["altura"])
            return [f"Volumen          = {r['volumen']:.4f} u³", f"Área superficial = {r['area_superficial']:.4f} u²"]
        if key in ("tetraedro", "octaedro", "dodecaedro", "icosaedro"):
            r = calcular_poliedro_regular(key, v["arista"])
            return [f"Volumen          = {r['volumen']:.4f} u³", f"Área superficial = {r['area_superficial']:.4f} u²"]
        if key == "prisma_irregular":
            vol = calcular_prisma_irregular(v["ab"], v["h"])
            return [f"Volumen = {v['ab']:g} × {v['h']:g} = {vol:.4f} u³"]
        if key == "piramide_irregular":
            vol = calcular_piramide_irregular(v["ab"], v["h"])
            return [f"Volumen = ({v['ab']:g} × {v['h']:g}) / 3 = {vol:.4f} u³"]
        if key == "solido_compuesto":
            vol = calcular_solido_compuesto(v["v1"], v["v2"], v["v_hueco"])
            return [f"Volumen neto = {v['v1']:g} + {v['v2']:g} - {v['v_hueco']:g} = {vol:.4f} u³"]
        if key == "poliedro_irregular":
            vol = calcular_poliedro_irregular(v["a1"], v["am"], v["a2"], v["h"])
            return [f"Volumen (Prismatoide) = {vol:.4f} u³"]
        vol = calcular_solido_irregular(v["vi"], v["vf"])
        return [
            f"V = {v['vf']:.2f} - {v['vi']:.2f} = {vol:.4f} cm³",
            "Método: Desplazamiento de fluido (Principio de Arquímedes).",
        ]

    def _redraw_last(self) -> None:
        fig_name = self.current_figura.get()
        if fig_name in FIGURAS_CONFIG and self._last_values:
            self._draw_shape(FIGURAS_CONFIG[fig_name]["key"], self._last_values)

    def _draw_shape(self, key: str, v: Dict[str, float]) -> None:
        c = self.canvas
        c.delete("all")
        w = max(c.winfo_width(), 400)
        h = max(c.winfo_height(), 400)
        cx, cy = w / 2, h / 2

        # Cuadrícula suave de fondo
        for x in range(0, w, 30):
            c.create_line(x, 0, x, h, fill="#E2E8F0")
        for y in range(0, h, 30):
            c.create_line(0, y, w, y, fill="#E2E8F0")

        fill_2d = "#BFDBFE"
        edge_2d = "#1D4ED8"
        accent = "#DC2626"

        if key == "cuadrado":
            side = min(w, h) * 0.48
            x0, y0, x1, y1 = cx - side / 2, cy - side / 2, cx + side / 2, cy + side / 2
            c.create_rectangle(x0, y0, x1, y1, fill=fill_2d, outline=edge_2d, width=3)
            c.create_text(cx, y1 + 22, text=f"l = {v['lado']:g}", fill="#0F172A", font=("Segoe UI", 11, "bold"))
            c.create_text(x1 + 36, cy, text=f"l = {v['lado']:g}", fill="#0F172A", font=("Segoe UI", 11, "bold"))

        elif key == "rectangulo":
            ratio = max(0.35, min(2.5, v["base"] / v["altura"]))
            rw = min(w * 0.65, h * 0.52 * ratio)
            rh = rw / ratio
            x0, y0, x1, y1 = cx - rw / 2, cy - rh / 2, cx + rw / 2, cy + rh / 2
            c.create_rectangle(x0, y0, x1, y1, fill=fill_2d, outline=edge_2d, width=3)
            c.create_text(cx, y1 + 22, text=f"b = {v['base']:g}", fill="#0F172A", font=("Segoe UI", 11, "bold"))
            c.create_text(x1 + 42, cy, text=f"h = {v['altura']:g}", fill="#0F172A", font=("Segoe UI", 11, "bold"))

        elif key == "triangulo":
            bw, bh = min(w, h) * 0.56, min(w, h) * 0.48
            p1 = (cx - bw / 2, cy + bh / 2)
            p2 = (cx + bw / 2, cy + bh / 2)
            p3 = (cx - bw * 0.08, cy - bh / 2)
            c.create_polygon(p1, p2, p3, fill=fill_2d, outline=edge_2d, width=3)
            c.create_line(p3[0], p3[1], p3[0], p1[1], fill=accent, dash=(5, 4), width=2)
            c.create_text(cx, p1[1] + 22, text=f"b = {v['base']:g}", fill="#0F172A", font=("Segoe UI", 11, "bold"))
            c.create_text(p3[0] + 32, cy + 10, text=f"h = {v['altura']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text((p1[0] + p3[0]) / 2 - 36, cy - 10, text=f"l1 = {v['l1']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text((p2[0] + p3[0]) / 2 + 40, cy - 10, text=f"l2 = {v['l2']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key == "circulo":
            r = min(w, h) * 0.27
            c.create_oval(cx - r, cy - r, cx + r, cy + r, fill=fill_2d, outline=edge_2d, width=3)
            c.create_line(cx, cy, cx + r, cy, fill=accent, width=2.5, arrow="last")
            c.create_oval(cx - 4, cy - 4, cx + 4, cy + 4, fill=accent, outline=accent)
            c.create_text(cx + r / 2, cy - 16, text=f"r = {v['radio']:g}", fill=accent, font=("Segoe UI", 11, "bold"))

        elif key == "rombo":
            dw = min(w, h) * 0.54
            dh = dw * max(0.4, min(1.4, v["d_menor"] / v["d_mayor"]))
            pts = [(cx, cy - dh / 2), (cx + dw / 2, cy), (cx, cy + dh / 2), (cx - dw / 2, cy)]
            c.create_polygon(pts, fill=fill_2d, outline=edge_2d, width=3)
            c.create_line(cx - dw / 2, cy, cx + dw / 2, cy, fill=accent, dash=(5, 4), width=2)
            c.create_line(cx, cy - dh / 2, cx, cy + dh / 2, fill="#059669", dash=(5, 4), width=2)
            c.create_text(cx + dw * 0.25, cy - 14, text=f"D = {v['d_mayor']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text(cx + 36, cy + dh * 0.22, text=f"d = {v['d_menor']:g}", fill="#059669", font=("Segoe UI", 10, "bold"))
            c.create_text(cx - dw * 0.34, cy - dh * 0.32, text=f"l = {v['lado']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key == "trapecio":
            bw = min(w, h) * 0.62
            tw = bw * max(0.3, min(0.85, v["b_menor"] / v["b_mayor"]))
            th = min(w, h) * 0.38
            pts = [(cx - tw / 2, cy - th / 2), (cx + tw / 2, cy - th / 2), (cx + bw / 2, cy + th / 2), (cx - bw / 2, cy + th / 2)]
            c.create_polygon(pts, fill=fill_2d, outline=edge_2d, width=3)
            c.create_line(cx - tw / 2, cy - th / 2, cx - tw / 2, cy + th / 2, fill=accent, dash=(5, 4), width=2)
            c.create_text(cx, cy - th / 2 - 18, text=f"b = {v['b_menor']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(cx, cy + th / 2 + 22, text=f"B = {v['b_mayor']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(cx - tw / 2 + 32, cy, text=f"h = {v['altura']:g}", fill=accent, font=("Segoe UI", 10, "bold"))

        elif key == "romboide":
            bw = min(w, h) * 0.48
            rh = min(w, h) * 0.34
            shift = bw * 0.24
            pts = [
                (cx - bw / 2 + shift, cy - rh / 2),
                (cx + bw / 2 + shift, cy - rh / 2),
                (cx + bw / 2 - shift, cy + rh / 2),
                (cx - bw / 2 - shift, cy + rh / 2),
            ]
            c.create_polygon(pts, fill=fill_2d, outline=edge_2d, width=3)
            c.create_line(pts[0][0], pts[0][1], pts[0][0], pts[3][1], fill=accent, dash=(5, 4), width=2)
            c.create_text(cx - shift * 0.3, pts[3][1] + 22, text=f"b = {v['base']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(pts[0][0] + 32, cy, text=f"h = {v['altura']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text(pts[3][0] - 26, cy - 6, text=f"a = {v['lado']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key in ("pentagono", "hexagono", "heptagono"):
            n = {"pentagono": 5, "hexagono": 6, "heptagono": 7}[key]
            r = min(w, h) * 0.30
            start_angle = -math.pi / 2 if n % 2 == 1 else -math.pi / 2 + math.pi / n
            pts = [
                (cx + r * math.cos(start_angle + 2 * math.pi * i / n), cy + r * math.sin(start_angle + 2 * math.pi * i / n))
                for i in range(n)
            ]
            c.create_polygon(pts, fill=fill_2d, outline=edge_2d, width=3)
            # Apotema al punto medio del lado inferior
            mid_idx = n // 2
            p_a, p_b = pts[mid_idx], pts[(mid_idx + 1) % n]
            mx, my = (p_a[0] + p_b[0]) / 2, (p_a[1] + p_b[1]) / 2
            c.create_oval(cx - 3, cy - 3, cx + 3, cy + 3, fill=accent, outline=accent)
            c.create_line(cx, cy, mx, my, fill=accent, dash=(5, 4), width=2)
            ap = v["lado"] / (2 * math.tan(math.pi / n))
            c.create_text(cx + 38, (cy + my) / 2, text=f"ap={ap:.2f}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text((pts[0][0] + pts[1][0]) / 2 + 34, (pts[0][1] + pts[1][1]) / 2 - 12, text=f"l = {v['lado']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key in ("cubo", "prisma"):
            dx, dy = 55, -45
            if key == "cubo":
                rw = rh = min(w, h) * 0.36
                lbl_x, lbl_y, lbl_z = f"a={v['arista']:g}", f"a={v['arista']:g}", f"a={v['arista']:g}"
            else:
                rw = min(w, h) * 0.42
                rh = min(w, h) * 0.28
                lbl_x, lbl_y, lbl_z = f"l={v['largo']:g}", f"a={v['ancho']:g}", f"h={v['altura']:g}"
            x0, y0, x1, y1 = cx - rw / 2 - 20, cy - rh / 2 + 20, cx + rw / 2 - 20, cy + rh / 2 + 20
            # Caras superior y lateral
            c.create_polygon([(x0, y0), (x0 + dx, y0 + dy), (x1 + dx, y0 + dy), (x1, y0)], fill="#93C5FD", outline="#1E40AF", width=2)
            c.create_polygon([(x1, y0), (x1 + dx, y0 + dy), (x1 + dx, y1 + dy), (x1, y1)], fill="#60A5FA", outline="#1E40AF", width=2)
            # Cara frontal
            c.create_rectangle(x0, y0, x1, y1, fill="#BFDBFE", outline="#1E40AF", width=2.5)
            c.create_line(x0, y1, x0 + dx, y1 + dy, fill="#1E40AF", dash=(4, 4))
            c.create_line(x0 + dx, y0 + dy, x0 + dx, y1 + dy, fill="#1E40AF", dash=(4, 4))
            c.create_line(x0 + dx, y1 + dy, x1 + dx, y1 + dy, fill="#1E40AF", dash=(4, 4))
            c.create_text((x0 + x1) / 2, y1 + 20, text=lbl_x, fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(x1 + dx / 2 + 28, y1 + dy / 2 + 12, text=lbl_y, fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(x1 + dx + 32, (y0 + y1) / 2 + dy, text=lbl_z, fill=accent, font=("Segoe UI", 10, "bold"))

        elif key == "cilindro":
            rx = min(w, h) * 0.22
            ry = rx * 0.35
            ch = min(w, h) * 0.44
            top_y, bot_y = cy - ch / 2, cy + ch / 2
            c.create_rectangle(cx - rx, top_y, cx + rx, bot_y, fill="#BFDBFE", outline="")
            c.create_oval(cx - rx, bot_y - ry, cx + rx, bot_y + ry, fill="#93C5FD", outline="#1E40AF", width=2)
            c.create_line(cx - rx, top_y, cx - rx, bot_y, fill="#1E40AF", width=2.5)
            c.create_line(cx + rx, top_y, cx + rx, bot_y, fill="#1E40AF", width=2.5)
            c.create_oval(cx - rx, top_y - ry, cx + rx, top_y + ry, fill="#DBEAFE", outline="#1E40AF", width=2.5)
            c.create_line(cx, top_y, cx + rx, top_y, fill=accent, width=2, arrow="last")
            c.create_text(cx + rx / 2, top_y - 16, text=f"r = {v['radio']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text(cx + rx + 38, cy, text=f"h = {v['altura']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key == "esfera":
            r = min(w, h) * 0.27
            c.create_oval(cx - r, cy - r, cx + r, cy + r, fill="#BFDBFE", outline="#1E40AF", width=3)
            c.create_oval(cx - r, cy - r * 0.32, cx + r, cy + r * 0.32, outline="#1D4ED8", dash=(5, 4), width=2)
            c.create_line(cx, cy, cx + r, cy, fill=accent, width=2.5, arrow="last")
            c.create_oval(cx - 4, cy - 4, cx + 4, cy + 4, fill=accent, outline=accent)
            c.create_text(cx + r / 2, cy - 18, text=f"r = {v['radio']:g}", fill=accent, font=("Segoe UI", 11, "bold"))

        elif key == "cono":
            rx = min(w, h) * 0.23
            ry = rx * 0.35
            ch = min(w, h) * 0.46
            apex = (cx, cy - ch / 2)
            base_y = cy + ch / 2
            c.create_polygon([apex, (cx - rx, base_y), (cx + rx, base_y)], fill="#BFDBFE", outline="")
            c.create_oval(cx - rx, base_y - ry, cx + rx, base_y + ry, fill="#93C5FD", outline="#1E40AF", width=2.5)
            c.create_line(apex[0], apex[1], cx - rx, base_y, fill="#1E40AF", width=2.5)
            c.create_line(apex[0], apex[1], cx + rx, base_y, fill="#1E40AF", width=2.5)
            c.create_line(cx, apex[1], cx, base_y, fill=accent, dash=(5, 4), width=2)
            c.create_line(cx, base_y, cx + rx, base_y, fill="#059669", width=2.5, arrow="last")
            c.create_text(cx + 34, cy, text=f"h = {v['altura']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text(cx + rx / 2, base_y + ry + 18, text=f"r = {v['radio']:g}", fill="#059669", font=("Segoe UI", 10, "bold"))

        elif key == "piramide":
            bw = min(w, h) * 0.44
            dx, dy = 52, -32
            p1 = (cx - bw / 2 - 20, cy + 80)
            p2 = (cx + bw / 2 - 20, cy + 80)
            p3 = (p2[0] + dx, p2[1] + dy)
            p4 = (p1[0] + dx, p1[1] + dy)
            apex = ((p1[0] + p3[0]) / 2, cy - 115)
            c.create_polygon([p1, p2, apex], fill="#BFDBFE", outline="#1E40AF", width=2.5)
            c.create_polygon([p2, p3, apex], fill="#93C5FD", outline="#1E40AF", width=2.5)
            c.create_line(p1[0], p1[1], p4[0], p4[1], fill="#1E40AF", dash=(4, 4))
            c.create_line(p4[0], p4[1], p3[0], p3[1], fill="#1E40AF", dash=(4, 4))
            c.create_line(p4[0], p4[1], apex[0], apex[1], fill="#1E40AF", dash=(4, 4))
            base_c = ((p1[0] + p3[0]) / 2, (p1[1] + p3[1]) / 2)
            c.create_line(apex[0], apex[1], base_c[0], base_c[1], fill=accent, dash=(5, 4), width=2)
            c.create_text(base_c[0] + 32, (apex[1] + base_c[1]) / 2, text=f"h = {v['altura']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text((p1[0] + p2[0]) / 2, p1[1] + 20, text=f"l = {v['largo']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text((p2[0] + p3[0]) / 2 + 28, (p2[1] + p3[1]) / 2 + 12, text=f"a = {v['ancho']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key in ("tetraedro", "octaedro", "dodecaedro", "icosaedro"):
            self._draw_platonic_3d(c, key, cx, cy, min(w, h) * 0.28, v["arista"])

        elif key == "irregular":
            vi, vf = v["vi"], v["vf"]
            max_v = max(vf * 1.2, 10.0)
            tank_w, tank_h = 110, 230
            left_cx, right_cx = cx - 120, cx + 120
            top_y, bot_y = cy - tank_h / 2, cy + tank_h / 2

            for title, tcx, lvl, show_stone in [
                (f"1. Estado Inicial (Vi = {vi:g})", left_cx, vi, False),
                (f"2. Sumergido (Vf = {vf:g})", right_cx, vf, True),
            ]:
                x0, x1 = tcx - tank_w / 2, tcx + tank_w / 2
                fill_h = (lvl / max_v) * (tank_h - 15)
                wy = bot_y - fill_h
                c.create_rectangle(x0, wy, x1, bot_y, fill="#7DD3FC", outline="")
                if show_stone:
                    c.create_polygon(
                        [
                            (tcx - 28, bot_y - 10),
                            (tcx - 35, bot_y - 36),
                            (tcx - 10, bot_y - 54),
                            (tcx + 24, bot_y - 45),
                            (tcx + 32, bot_y - 18),
                            (tcx + 8, bot_y - 6),
                        ],
                        fill="#64748B",
                        outline="#334155",
                        width=2,
                    )
                c.create_line(x0, top_y, x0, bot_y, x1, bot_y, x1, top_y, fill="#0F172A", width=3)
                for tick in range(1, 5):
                    ty = bot_y - (tank_h - 15) * (tick / 4)
                    c.create_line(x0, ty, x0 + 12, ty, fill="#475569", width=1.5)
                c.create_line(x0, wy, x1, wy, fill="#0284C7", width=2)
                c.create_text(tcx, bot_y + 24, text=title, fill="#0F172A", font=("Segoe UI", 10, "bold"))

            c.create_text(
                cx,
                top_y - 28,
                text=f"Volumen desplazado: V = Vf - Vi = {vf - vi:.2f} cm³",
                fill="#0F172A",
                font=("Segoe UI", 12, "bold"),
            )

        elif key == "semicirculo":
            r = min(w, h) * 0.28
            c.create_arc(cx - r, cy + 20 - r, cx + r, cy + 20 + r, start=0, extent=180, fill=fill_2d, outline=edge_2d, width=3)
            c.create_line(cx, cy + 20, cx + r, cy + 20, fill=accent, width=2.5, arrow="last")
            c.create_text(cx + r / 2, cy + 4, text=f"r = {v['radio']:g}", fill=accent, font=("Segoe UI", 11, "bold"))
            c.create_text(cx, cy + 42, text=f"d = {2 * v['radio']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key == "ovalo":
            rx = min(w, h) * 0.34
            ry = rx * max(0.32, min(0.95, v["b"] / v["a"]))
            c.create_oval(cx - rx, cy - ry, cx + rx, cy + ry, fill=fill_2d, outline=edge_2d, width=3)
            c.create_line(cx, cy, cx + rx, cy, fill=accent, width=2, arrow="last")
            c.create_line(cx, cy, cx, cy - ry, fill="#059669", width=2, arrow="last")
            c.create_text(cx + rx / 2, cy + 16, text=f"a = {v['a']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text(cx - 28, cy - ry / 2, text=f"b = {v['b']:g}", fill="#059669", font=("Segoe UI", 10, "bold"))

        elif key == "corazon":
            px = min(w, h) * 0.13
            d = px * math.sqrt(2)
            y0 = cy - d * 0.85
            p_left = (cx - d, y0 + d)
            p_notch = (cx, y0)
            p_right = (cx + d, y0 + d)
            p_bot = (cx, y0 + 2 * d)
            # Dos semicírculos superiores + cuadrado rotado
            c1 = (cx - d / 2, y0 + d / 2)
            c2 = (cx + d / 2, y0 + d / 2)
            c.create_oval(c1[0] - px, c1[1] - px, c1[0] + px, c1[1] + px, fill="#FECDD3", outline="#BE123C", width=2.5)
            c.create_oval(c2[0] - px, c2[1] - px, c2[0] + px, c2[1] + px, fill="#FECDD3", outline="#BE123C", width=2.5)
            c.create_polygon([p_left, p_notch, p_right, p_bot], fill="#FECDD3", outline="")
            c.create_line(p_left[0], p_left[1], p_bot[0], p_bot[1], p_right[0], p_right[1], fill="#BE123C", width=2.5)
            c.create_line(p_left[0], p_left[1], p_notch[0], p_notch[1], p_right[0], p_right[1], fill="#9F1239", dash=(4, 4), width=1.5)
            c.create_line(c2[0], c2[1], c2[0] + px, c2[1], fill="#0F172A", width=2, arrow="last")
            c.create_text(c2[0] + px / 2, c2[1] - 14, text=f"r = {v['radio']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key in ("estrella5", "estrella6"):
            n_p = 5 if key == "estrella5" else 6
            r_out = min(w, h) * 0.32
            r_in = r_out * max(0.18, min(0.88, v["r_int"] / v["r_ext"]))
            pts = []
            for i in range(2 * n_p):
                rad = r_out if i % 2 == 0 else r_in
                ang = -math.pi / 2 + i * math.pi / n_p
                pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
            c.create_polygon(pts, fill="#FDE68A", outline="#B45309", width=2.5)
            c.create_line(cx, cy, pts[0][0], pts[0][1], fill=accent, dash=(4, 4), width=2)
            c.create_line(cx, cy, pts[1][0], pts[1][1], fill="#059669", dash=(4, 4), width=2)
            c.create_text(cx - 32, cy - r_out * 0.55, text=f"R = {v['r_ext']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text(cx + 38, cy - r_in * 0.35, text=f"r = {v['r_int']:g}", fill="#059669", font=("Segoe UI", 10, "bold"))

        elif key == "prisma_irregular":
            top_pts = [(cx - 75, cy - 55), (cx - 10, cy - 80), (cx + 75, cy - 60), (cx + 55, cy - 22), (cx - 45, cy - 18)]
            bot_pts = [(x, y + 115) for x, y in top_pts]
            c.create_polygon(bot_pts, fill="#93C5FD", outline="#1E40AF", width=2)
            for idx in range(len(top_pts)):
                nx = (idx + 1) % len(top_pts)
                c.create_polygon([top_pts[idx], top_pts[nx], bot_pts[nx], bot_pts[idx]], fill="#BFDBFE", outline="#1E40AF", width=1.8)
            c.create_polygon(top_pts, fill="#DBEAFE", outline="#1E40AF", width=2.5)
            c.create_text(cx, cy - 48, text=f"Ab = {v['ab']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(cx + 108, cy + 5, text=f"h = {v['h']:g}", fill=accent, font=("Segoe UI", 10, "bold"))

        elif key == "piramide_irregular":
            base_pts = [(cx - 85, cy + 68), (cx - 25, cy + 92), (cx + 85, cy + 70), (cx + 52, cy + 25), (cx - 45, cy + 22)]
            apex = (cx + 5, cy - 95)
            c.create_polygon(base_pts, fill="#93C5FD", outline="#1E40AF", width=2)
            for idx in range(len(base_pts)):
                nx = (idx + 1) % len(base_pts)
                c.create_polygon([base_pts[idx], base_pts[nx], apex], fill="#BFDBFE", outline="#1E40AF", width=1.8)
            c.create_line(apex[0], apex[1], cx, cy + 56, fill=accent, dash=(5, 4), width=2)
            c.create_text(cx + 36, cy - 12, text=f"h = {v['h']:g}", fill=accent, font=("Segoe UI", 10, "bold"))
            c.create_text(cx, cy + 112, text=f"Ab = {v['ab']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))

        elif key == "solido_compuesto":
            # Bloque principal V1 + cuerpo superior V2 - hueco Vh
            c.create_rectangle(cx - 105, cy - 10, cx + 105, cy + 80, fill="#BFDBFE", outline="#1E40AF", width=2.5)
            c.create_rectangle(cx - 55, cy - 82, cx + 55, cy - 10, fill="#93C5FD", outline="#1E40AF", width=2.5)
            c.create_oval(cx - 28, cy + 12, cx + 28, cy + 60, fill="#F8FAFC", outline=accent, dash=(4, 3), width=2)
            c.create_text(cx, cy - 46, text=f"+ V2 = {v['v2']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(cx - 65, cy + 36, text=f"V1 = {v['v1']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(cx, cy + 36, text=f"-Vh={v['v_hueco']:g}", fill=accent, font=("Segoe UI", 9, "bold"))

        elif key == "poliedro_irregular":
            p_inf = [(cx - 95, cy + 75), (cx + 85, cy + 82), (cx + 105, cy + 45), (cx - 65, cy + 38)]
            p_med = [(cx - 72, cy + 4), (cx + 68, cy + 8), (cx + 80, cy - 18), (cx - 50, cy - 22)]
            p_sup = [(cx - 48, cy - 68), (cx + 42, cy - 62), (cx + 55, cy - 85), (cx - 32, cy - 88)]
            for idx in range(4):
                nx = (idx + 1) % 4
                c.create_polygon([p_inf[idx], p_inf[nx], p_sup[nx], p_sup[idx]], fill="#BFDBFE", outline="#1E40AF", width=1.8)
            c.create_polygon(p_sup, fill="#DBEAFE", outline="#1E40AF", width=2)
            c.create_polygon(p_med, fill="", outline="#059669", dash=(5, 4), width=2)
            c.create_text(cx + 128, cy - 72, text=f"A2={v['a2']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(cx + 128, cy - 6, text=f"Am={v['am']:g}", fill="#059669", font=("Segoe UI", 10, "bold"))
            c.create_text(cx + 128, cy + 62, text=f"A1={v['a1']:g}", fill="#0F172A", font=("Segoe UI", 10, "bold"))
            c.create_text(cx - 120, cy, text=f"h={v['h']:g}", fill=accent, font=("Segoe UI", 10, "bold"))

    def _draw_platonic_3d(
        self, c: tk.Canvas, key: str, cx: float, cy: float, radius: float, arista: float
    ) -> None:
        phi = (1 + math.sqrt(5)) / 2
        meshes = {
            "tetraedro": (
                [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)],
                [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)],
            ),
            "octaedro": (
                [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)],
                [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)],
            ),
            "icosaedro": (
                [
                    (0, 1, phi), (0, -1, phi), (0, 1, -phi), (0, -1, -phi),
                    (1, phi, 0), (-1, phi, 0), (1, -phi, 0), (-1, -phi, 0),
                    (phi, 0, 1), (-phi, 0, 1), (phi, 0, -1), (-phi, 0, -1),
                ],
                [
                    (0, 1, 8), (0, 1, 9), (0, 4, 5), (0, 4, 8), (0, 5, 9),
                    (1, 6, 7), (1, 6, 8), (1, 7, 9), (2, 3, 10), (2, 3, 11),
                    (2, 4, 5), (2, 4, 10), (2, 5, 11), (3, 6, 7), (3, 6, 10),
                    (3, 7, 11), (4, 8, 10), (5, 9, 11), (6, 8, 10), (7, 9, 11),
                ],
            ),
            "dodecaedro": (
                [
                    (0.53934, 0.0, 1.41202), (-0.53934, 0.0, 1.41202), (0.0, 1.41202, 0.53934),
                    (0.87268, 0.87268, 0.87268), (-0.87268, 0.87268, 0.87268), (0.0, -1.41202, 0.53934),
                    (0.87268, -0.87268, 0.87268), (-0.87268, -0.87268, 0.87268), (0.53934, 0.0, -1.41202),
                    (-0.53934, 0.0, -1.41202), (0.0, 1.41202, -0.53934), (0.87268, 0.87268, -0.87268),
                    (-0.87268, 0.87268, -0.87268), (0.0, -1.41202, -0.53934), (0.87268, -0.87268, -0.87268),
                    (-0.87268, -0.87268, -0.87268), (1.41202, 0.53934, 0.0), (-1.41202, 0.53934, 0.0),
                    (1.41202, -0.53934, 0.0), (-1.41202, -0.53934, 0.0),
                ],
                [
                    (4, 1, 0, 3, 2), (5, 6, 0, 1, 7), (10, 11, 8, 9, 12), (15, 9, 8, 14, 13),
                    (11, 10, 2, 3, 16), (17, 4, 2, 10, 12), (18, 6, 5, 13, 14), (15, 13, 5, 7, 19),
                    (16, 3, 0, 6, 18), (19, 7, 1, 4, 17), (18, 14, 8, 11, 16), (17, 12, 9, 15, 19),
                ],
            ),
        }
        verts, faces = meshes[key]
        max_r = max(math.sqrt(x * x + y * y + z * z) for x, y, z in verts)
        scale = radius / max_r
        ay, ax = 0.55, 0.42
        cy_a, sy_a = math.cos(ay), math.sin(ay)
        cx_a, sx_a = math.cos(ax), math.sin(ax)

        rot = []
        for x, y, z in verts:
            x1, z1 = x * cy_a + z * sy_a, -x * sy_a + z * cy_a
            y2, z2 = y * cx_a - z1 * sx_a, y * sx_a + z1 * cx_a
            rot.append((x1 * scale, y2 * scale, z2 * scale))

        shades = ["#93C5FD", "#BFDBFE", "#DBEAFE", "#60A5FA"]
        ordered_faces = sorted(faces, key=lambda f: sum(rot[i][2] for i in f) / len(f))
        for idx, face in enumerate(ordered_faces):
            pts = [(cx + rot[i][0], cy - rot[i][1]) for i in face]
            avg_z = sum(rot[i][2] for i in face) / len(face)
            fill = shades[min(3, max(0, int((avg_z / radius + 0.6) * 2.5)))]
            c.create_polygon(pts, fill=fill, outline="#1E40AF", width=2)
        c.create_text(cx, cy + radius + 24, text=f"Arista a = {arista:g}", fill="#0F172A", font=("Segoe UI", 11, "bold"))


if __name__ == "__main__":
    app = CalculadoraGeometricaApp()
    app.mainloop()
