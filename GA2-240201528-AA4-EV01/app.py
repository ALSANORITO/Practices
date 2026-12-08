import math
import os
from typing import Any, Dict

from flask import Flask, jsonify, render_template, request

from calculadora_geometrica import (
    calcular_cilindro,
    calcular_circulo,
    calcular_cono,
    calcular_cuadrado,
    calcular_cubo,
    calcular_esfera,
    calcular_piramide,
    calcular_poliedro_regular,
    calcular_poligono_regular,
    calcular_prisma,
    calcular_rectangulo,
    calcular_rombo,
    calcular_romboide,
    calcular_solido_irregular,
    calcular_trapecio,
    calcular_triangulo,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, "templates"))

FIGURAS_META: Dict[str, Dict[str, Any]] = {
    "cuadrado": {
        "nombre": "Cuadrado",
        "categoria": "planas",
        "campos": [{"key": "lado", "label": "Lado (l)", "default": 5}],
        "formulas": ["Perímetro: P = 4 · l", "Área: A = l²"],
    },
    "rectangulo": {
        "nombre": "Rectángulo",
        "categoria": "planas",
        "campos": [
            {"key": "base", "label": "Base (b)", "default": 8},
            {"key": "altura", "label": "Altura (h)", "default": 4},
        ],
        "formulas": ["Perímetro: P = 2 · (b + h)", "Área: A = b · h"],
    },
    "triangulo": {
        "nombre": "Triángulo",
        "categoria": "planas",
        "campos": [
            {"key": "base", "label": "Base (b)", "default": 6},
            {"key": "altura", "label": "Altura (h)", "default": 4},
            {"key": "l1", "label": "Lado 1 (l1)", "default": 5},
            {"key": "l2", "label": "Lado 2 (l2)", "default": 5},
        ],
        "formulas": ["Perímetro: P = b + l₁ + l₂", "Área: A = (b · h) / 2"],
    },
    "circulo": {
        "nombre": "Círculo",
        "categoria": "planas",
        "campos": [{"key": "radio", "label": "Radio (r)", "default": 5}],
        "formulas": ["Perímetro: P = 2 · π · r", "Área: A = π · r²"],
    },
    "rombo": {
        "nombre": "Rombo",
        "categoria": "planas",
        "campos": [
            {"key": "lado", "label": "Lado (l)", "default": 5},
            {"key": "d_mayor", "label": "Diagonal mayor (D)", "default": 8},
            {"key": "d_menor", "label": "Diagonal menor (d)", "default": 6},
        ],
        "formulas": ["Perímetro: P = 4 · l", "Área: A = (D · d) / 2"],
    },
    "trapecio": {
        "nombre": "Trapecio",
        "categoria": "planas",
        "campos": [
            {"key": "b_mayor", "label": "Base mayor (B)", "default": 10},
            {"key": "b_menor", "label": "Base menor (b)", "default": 6},
            {"key": "altura", "label": "Altura (h)", "default": 4},
            {"key": "l1", "label": "Lado lateral 1 (l1)", "default": 4.5},
            {"key": "l2", "label": "Lado lateral 2 (l2)", "default": 4.5},
        ],
        "formulas": ["Perímetro: P = B + b + l₁ + l₂", "Área: A = ((B + b) · h) / 2"],
    },
    "romboide": {
        "nombre": "Romboide",
        "categoria": "planas",
        "campos": [
            {"key": "base", "label": "Base (b)", "default": 8},
            {"key": "altura", "label": "Altura (h)", "default": 4},
            {"key": "lado", "label": "Lado oblicuo (a)", "default": 5},
        ],
        "formulas": ["Perímetro: P = 2 · (b + a)", "Área: A = b · h"],
    },
    "pentagono": {
        "nombre": "Pentágono",
        "categoria": "planas",
        "campos": [{"key": "lado", "label": "Lado (l)", "default": 6}],
        "formulas": [
            "Perímetro: P = 5 · l",
            "Apotema: ap = l / (2 · tan(π/5)) | Área: A = (P · ap) / 2",
        ],
    },
    "hexagono": {
        "nombre": "Hexágono",
        "categoria": "planas",
        "campos": [{"key": "lado", "label": "Lado (l)", "default": 6}],
        "formulas": [
            "Perímetro: P = 6 · l",
            "Apotema: ap = l / (2 · tan(π/6)) | Área: A = (P · ap) / 2",
        ],
    },
    "heptagono": {
        "nombre": "Heptágono",
        "categoria": "planas",
        "campos": [{"key": "lado", "label": "Lado (l)", "default": 6}],
        "formulas": [
            "Perímetro: P = 7 · l",
            "Apotema: ap = l / (2 · tan(π/7)) | Área: A = (P · ap) / 2",
        ],
    },
    "cubo": {
        "nombre": "Cubo",
        "categoria": "solidos",
        "campos": [{"key": "arista", "label": "Arista (a)", "default": 4}],
        "formulas": ["Volumen: V = a³", "Área superficial: As = 6 · a²"],
    },
    "prisma": {
        "nombre": "Prisma Rectangular",
        "categoria": "solidos",
        "campos": [
            {"key": "largo", "label": "Largo (l)", "default": 8},
            {"key": "ancho", "label": "Ancho (a)", "default": 5},
            {"key": "altura", "label": "Altura (h)", "default": 4},
        ],
        "formulas": ["Volumen: V = l · a · h", "Área superficial: As = 2·(l·a + l·h + a·h)"],
    },
    "cilindro": {
        "nombre": "Cilindro",
        "categoria": "solidos",
        "campos": [
            {"key": "radio", "label": "Radio (r)", "default": 3},
            {"key": "altura", "label": "Altura (h)", "default": 7},
        ],
        "formulas": ["Volumen: V = π · r² · h", "Área superficial: As = 2 · π · r · (r + h)"],
    },
    "esfera": {
        "nombre": "Esfera",
        "categoria": "solidos",
        "campos": [{"key": "radio", "label": "Radio (r)", "default": 4}],
        "formulas": ["Volumen: V = (4/3) · π · r³", "Área superficial: As = 4 · π · r²"],
    },
    "cono": {
        "nombre": "Cono",
        "categoria": "solidos",
        "campos": [
            {"key": "radio", "label": "Radio (r)", "default": 3},
            {"key": "altura", "label": "Altura (h)", "default": 6},
        ],
        "formulas": [
            "Volumen: V = (π · r² · h) / 3",
            "Área superficial: As = π · r · (r + g), g = √(r² + h²)",
        ],
    },
    "piramide": {
        "nombre": "Pirámide Rectangular",
        "categoria": "solidos",
        "campos": [
            {"key": "largo", "label": "Largo base (l)", "default": 6},
            {"key": "ancho", "label": "Ancho base (a)", "default": 4},
            {"key": "altura", "label": "Altura (h)", "default": 7},
        ],
        "formulas": ["Volumen: V = (l · a · h) / 3", "Área superficial: As = Ab + Al"],
    },
    "tetraedro": {
        "nombre": "Tetraedro Regular",
        "categoria": "solidos",
        "campos": [{"key": "arista", "label": "Arista (a)", "default": 5}],
        "formulas": ["Volumen: V = (√2 / 12) · a³", "Área superficial: As = √3 · a²"],
    },
    "octaedro": {
        "nombre": "Octaedro Regular",
        "categoria": "solidos",
        "campos": [{"key": "arista", "label": "Arista (a)", "default": 5}],
        "formulas": ["Volumen: V = (√2 / 3) · a³", "Área superficial: As = 2√3 · a²"],
    },
    "dodecaedro": {
        "nombre": "Dodecaedro Regular",
        "categoria": "solidos",
        "campos": [{"key": "arista", "label": "Arista (a)", "default": 4}],
        "formulas": [
            "Volumen: V = ((15 + 7√5) / 4) · a³",
            "Área superficial: As = 3√(25 + 10√5) · a²",
        ],
    },
    "icosaedro": {
        "nombre": "Icosaedro Regular",
        "categoria": "solidos",
        "campos": [{"key": "arista", "label": "Arista (a)", "default": 4}],
        "formulas": [
            "Volumen: V = (5(3 + √5) / 12) · a³",
            "Área superficial: As = 5√3 · a²",
        ],
    },
    "irregular": {
        "nombre": "Sólido Irregular (Arquímedes)",
        "categoria": "irregular",
        "campos": [
            {"key": "vi", "label": "Volumen inicial Vi (mL / cm³)", "default": 100},
            {"key": "vf", "label": "Volumen final Vf (mL / cm³)", "default": 145},
        ],
        "formulas": [
            "Principio de Arquímedes (Desplazamiento): V = Vf - Vi",
            "Equivalencia: 1 mL = 1 cm³",
        ],
    },
}


def _parse_params(figura: str, raw_params: Dict[str, Any]) -> Dict[str, float]:
    meta = FIGURAS_META[figura]
    parsed: Dict[str, float] = {}
    allow_zero = figura == "irregular"
    for campo in meta["campos"]:
        key = campo["key"]
        if key not in raw_params:
            raise ValueError(f"Falta el parámetro '{campo['label']}'.")
        try:
            val = float(str(raw_params[key]).strip().replace(",", "."))
        except (TypeError, ValueError) as exc:
            raise ValueError(f"'{campo['label']}' debe ser un número válido.") from exc
        if not math.isfinite(val):
            raise ValueError(f"'{campo['label']}' debe ser un número finito.")
        if allow_zero:
            if val < 0:
                raise ValueError(f"'{campo['label']}' no puede ser negativo.")
        elif val <= 0:
            raise ValueError(f"'{campo['label']}' debe ser mayor que 0.")
        parsed[key] = val
    return parsed


def _compute(figura: str, v: Dict[str, float]) -> Dict[str, Any]:
    if figura == "cuadrado":
        r = calcular_cuadrado(v["lado"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"P = 4 × {v['lado']:g} = {r['perimetro']:.4f} u",
                f"A = ({v['lado']:g})² = {r['area']:.4f} u²",
            ],
        }
    if figura == "rectangulo":
        r = calcular_rectangulo(v["base"], v["altura"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"P = 2 × ({v['base']:g} + {v['altura']:g}) = {r['perimetro']:.4f} u",
                f"A = {v['base']:g} × {v['altura']:g} = {r['area']:.4f} u²",
            ],
        }
    if figura == "triangulo":
        r = calcular_triangulo(v["base"], v["altura"], v["l1"], v["l2"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"P = {v['base']:g} + {v['l1']:g} + {v['l2']:g} = {r['perimetro']:.4f} u",
                f"A = ({v['base']:g} × {v['altura']:g}) / 2 = {r['area']:.4f} u²",
            ],
        }
    if figura == "circulo":
        r = calcular_circulo(v["radio"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"P = 2 × π × {v['radio']:g} = {r['perimetro']:.4f} u",
                f"A = π × ({v['radio']:g})² = {r['area']:.4f} u²",
            ],
        }
    if figura == "rombo":
        r = calcular_rombo(v["lado"], v["d_mayor"], v["d_menor"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"P = 4 × {v['lado']:g} = {r['perimetro']:.4f} u",
                f"A = ({v['d_mayor']:g} × {v['d_menor']:g}) / 2 = {r['area']:.4f} u²",
            ],
        }
    if figura == "trapecio":
        r = calcular_trapecio(v["b_mayor"], v["b_menor"], v["altura"], v["l1"], v["l2"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"P = {v['b_mayor']:g} + {v['b_menor']:g} + {v['l1']:g} + {v['l2']:g} = {r['perimetro']:.4f} u",
                f"A = (({v['b_mayor']:g} + {v['b_menor']:g}) × {v['altura']:g}) / 2 = {r['area']:.4f} u²",
            ],
        }
    if figura == "romboide":
        r = calcular_romboide(v["base"], v["altura"], v["lado"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"P = 2 × ({v['base']:g} + {v['lado']:g}) = {r['perimetro']:.4f} u",
                f"A = {v['base']:g} × {v['altura']:g} = {r['area']:.4f} u²",
            ],
        }
    if figura in ("pentagono", "hexagono", "heptagono"):
        n = {"pentagono": 5, "hexagono": 6, "heptagono": 7}[figura]
        r = calcular_poligono_regular(n, v["lado"])
        return {
            "resultados": [
                {"etiqueta": "Perímetro (P)", "valor": f"{r['perimetro']:.4f}", "unidad": "u"},
                {"etiqueta": "Área (A)", "valor": f"{r['area']:.4f}", "unidad": "u²"},
                {"etiqueta": "Apotema (ap)", "valor": f"{r['apotema']:.4f}", "unidad": "u"},
            ],
            "pasos": [
                f"P = {n} × {v['lado']:g} = {r['perimetro']:.4f} u",
                f"ap = {v['lado']:g} / (2 × tan(π/{n})) = {r['apotema']:.4f} u",
                f"A = ({r['perimetro']:.4f} × {r['apotema']:.4f}) / 2 = {r['area']:.4f} u²",
            ],
        }
    if figura == "cubo":
        r = calcular_cubo(v["arista"])
        return {
            "resultados": [
                {"etiqueta": "Volumen (V)", "valor": f"{r['volumen']:.4f}", "unidad": "u³"},
                {"etiqueta": "Área Superficial (As)", "valor": f"{r['area_superficial']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"V = ({v['arista']:g})³ = {r['volumen']:.4f} u³",
                f"As = 6 × ({v['arista']:g})² = {r['area_superficial']:.4f} u²",
            ],
        }
    if figura == "prisma":
        r = calcular_prisma(v["largo"], v["ancho"], v["altura"])
        return {
            "resultados": [
                {"etiqueta": "Volumen (V)", "valor": f"{r['volumen']:.4f}", "unidad": "u³"},
                {"etiqueta": "Área Superficial (As)", "valor": f"{r['area_superficial']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"V = {v['largo']:g} × {v['ancho']:g} × {v['altura']:g} = {r['volumen']:.4f} u³",
                f"As = 2×({v['largo']:g}·{v['ancho']:g} + {v['largo']:g}·{v['altura']:g} + {v['ancho']:g}·{v['altura']:g}) = {r['area_superficial']:.4f} u²",
            ],
        }
    if figura == "cilindro":
        r = calcular_cilindro(v["radio"], v["altura"])
        return {
            "resultados": [
                {"etiqueta": "Volumen (V)", "valor": f"{r['volumen']:.4f}", "unidad": "u³"},
                {"etiqueta": "Área Superficial (As)", "valor": f"{r['area_superficial']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"V = π × ({v['radio']:g})² × {v['altura']:g} = {r['volumen']:.4f} u³",
                f"As = 2 × π × {v['radio']:g} × ({v['radio']:g} + {v['altura']:g}) = {r['area_superficial']:.4f} u²",
            ],
        }
    if figura == "esfera":
        r = calcular_esfera(v["radio"])
        return {
            "resultados": [
                {"etiqueta": "Volumen (V)", "valor": f"{r['volumen']:.4f}", "unidad": "u³"},
                {"etiqueta": "Área Superficial (As)", "valor": f"{r['area_superficial']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"V = (4/3) × π × ({v['radio']:g})³ = {r['volumen']:.4f} u³",
                f"As = 4 × π × ({v['radio']:g})² = {r['area_superficial']:.4f} u²",
            ],
        }
    if figura == "cono":
        r = calcular_cono(v["radio"], v["altura"])
        g = math.hypot(v["radio"], v["altura"])
        return {
            "resultados": [
                {"etiqueta": "Volumen (V)", "valor": f"{r['volumen']:.4f}", "unidad": "u³"},
                {"etiqueta": "Área Superficial (As)", "valor": f"{r['area_superficial']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"V = (π × ({v['radio']:g})² × {v['altura']:g}) / 3 = {r['volumen']:.4f} u³",
                f"g = √({v['radio']:g}² + {v['altura']:g}²) = {g:.4f} → As = {r['area_superficial']:.4f} u²",
            ],
        }
    if figura == "piramide":
        r = calcular_piramide(v["largo"], v["ancho"], v["altura"])
        return {
            "resultados": [
                {"etiqueta": "Volumen (V)", "valor": f"{r['volumen']:.4f}", "unidad": "u³"},
                {"etiqueta": "Área Superficial (As)", "valor": f"{r['area_superficial']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"V = ({v['largo']:g} × {v['ancho']:g} × {v['altura']:g}) / 3 = {r['volumen']:.4f} u³",
                f"As = Ab + Al = {r['area_superficial']:.4f} u²",
            ],
        }
    if figura in ("tetraedro", "octaedro", "dodecaedro", "icosaedro"):
        r = calcular_poliedro_regular(figura, v["arista"])
        return {
            "resultados": [
                {"etiqueta": "Volumen (V)", "valor": f"{r['volumen']:.4f}", "unidad": "u³"},
                {"etiqueta": "Área Superficial (As)", "valor": f"{r['area_superficial']:.4f}", "unidad": "u²"},
            ],
            "pasos": [
                f"Arista a = {v['arista']:g} u",
                f"V = {r['volumen']:.4f} u³ | As = {r['area_superficial']:.4f} u²",
            ],
        }
    vol = calcular_solido_irregular(v["vi"], v["vf"])
    return {
        "resultados": [
            {"etiqueta": "Volumen Desplazado (V)", "valor": f"{vol:.4f}", "unidad": "cm³ (mL)"},
        ],
        "pasos": [
            f"V = Vf - Vi = {v['vf']:g} - {v['vi']:g} = {vol:.4f} cm³",
            "Método: Principio de Arquímedes (desplazamiento de fluido).",
        ],
    }


@app.route("/")
def index() -> str:
    return render_template("index.html", figuras_meta=FIGURAS_META)


@app.route("/api/calcular", methods=["POST"])
def api_calcular():
    data = request.get_json(silent=True) or {}
    figura = str(data.get("figura", "")).strip()
    if figura not in FIGURAS_META:
        return jsonify({"ok": False, "error": "Figura no reconocida."}), 400
    try:
        valores = _parse_params(figura, data.get("params", {}))
        salida = _compute(figura, valores)
    except ValueError as err:
        return jsonify({"ok": False, "error": str(err)}), 400

    return jsonify(
        {
            "ok": True,
            "figura": figura,
            "nombre": FIGURAS_META[figura]["nombre"],
            "formulas": FIGURAS_META[figura]["formulas"],
            "valores": valores,
            **salida,
        }
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5050"))
    host = "0.0.0.0" if (os.environ.get("RENDER") or "PORT" in os.environ) else "127.0.0.1"
    app.run(host=host, port=port, debug=False)
