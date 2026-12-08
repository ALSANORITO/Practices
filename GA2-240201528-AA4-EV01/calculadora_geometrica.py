import math
from typing import Dict

DIAGRAMS: Dict[str, str] = {
    "cuadrado": r"""
    +-------+
    |       |  l
    +-------+
        l
    """,
    "rectangulo": r"""
    +---------------+
    |               |  h
    +---------------+
            b
    """,
    "triangulo": r"""
        /\
       / |\
      / h| \  l2
   l1/   |  \
    /____|___\
         b
    """,
    "circulo": r'''
       .-""""-.
     .'   |r  '.
    /     o-----\
    |           |
    \           /
     '.       .'
       '-....-'
    ''',
    "rombo": r"""
         /\
        /  \  l
       / d  \
      <---+--->
       \  D /
        \  /
         \/
    """,
    "trapecio": r"""
        _______
       /   b   \
    l1/   |h    \l2
     /____|______\
          B
    """,
    "romboide": r"""
         _______________
        /|             /
     a / | h          / a
      /__|___________/
             b
    """,
    "pentagono": r"""
           /\
          /  \
         /    \
        |  ap  | l
         \ |  /
          \__/
           l
    """,
    "hexagono": r"""
          ____
         /    \  l
        /  ap  \
        \  |   /
         \____/
           l
    """,
    "heptagono": r"""
           /\
          /  \  l
         | ap |
         \  | /
          \__/
           l
    """,
    "cubo": r"""
        +------+
       /      /|
      +------+ | a
      |      | +
      |      |/
      +------+
          a
    """,
    "prisma": r"""
         +------------+
        /            /|
       +------------+ | h
       |            | +
       |            |/  a
       +------------+
             l
    """,
    "cilindro": r"""
        .-------.
       /    r    \
      |   +---+   |
      |           | h
      |           |
      '-----------'
    """,
    "esfera": r'''
         .-""""-.
       .'  ___   '.
      /  .'   '.   \
     |  |    r--o   |
      \  '.___.'   /
       '.         .'
         '-....-'
    ''',
    "cono": r"""
          /\
         / |\
        / h| \
       /   |r \
      /____o___\
      '._______.'
    """,
    "piramide": r"""
           /\
          /||\
         / || \  h
        /  ||  \
       /___||___\ a
      /____/____/
           l
    """,
    "tetraedro": r"""
           /\
          /||\
         / || \
        /  ||  \  a
       /___||___\
          a
    """,
    "octaedro": r"""
           /\
          /||\
         / || \
        <--+---> a
         \ || /
          \||/
           \/
    """,
    "dodecaedro": r"""
          .---.
        .' \ / '.
       /  .-+-.  \  a
       \  |   |  /
        '. \_/ .'
          '---'
    """,
    "icosaedro": r"""
           /\
         ./__\.
        / \  / \  a
        \ /__\/
         '.__.'
    """,
    "irregular": r"""
      |         |      |         |
      | ~~~~~~~ | Vf   | ~~~~~~~ |
      |         |      |  .---.  |  V = Vf - Vi
      | ~~~~~~~ | Vi   | (  *  ) |
      |_________|      |__'---'__|
      Inicial (Vi)      Sumergido (Vf)
    """,
    "semicirculo": r'''
          .-""""-.
        .'    |r  '.
       /      |     \
      +-------o------+
             2r
    ''',
    "ovalo": r"""
         .----------.
       .'     |b     '.
      (       o--------)
       '.     a      .'
         '----------'
    """,
    "corazon": r"""
        .---.   .---.
       /  r  \ /     \
      (       v       )
       \             /
        '.         .'
          '.     .'
            '. .'
              v
    """,
    "estrella5": r"""
             /\
        ____/  \____
        \   R  r   /
         \  o     /
         /   /\   \
        /___/  \___\
    """,
    "estrella6": r"""
             /\
         ___/  \___
         \  R   r /
         /__o_____\
         /  \  /  \
        /____\/____\
    """,
    "prisma_irregular": r"""
          .-----.
         /  Ab   \
        |'._____.'|
        |         | h
        |  .---.  |
         \_______/
    """,
    "piramide_irregular": r"""
             /\
            /||\
           / || \  h
          /  ||  \
         /  .||.  \
        '---Ab----'
    """,
    "solido_compuesto": r"""
           .---.
          |  V2 |
        +-+-----+-+
        |  V1 - Vh|
        +---------+
    """,
    "poliedro_irregular": r"""
          .-----.  A2
         /       \
        |   Am    | h
         \_______/ A1
    """,
}


def show_diagram(key: str) -> None:
    if key in DIAGRAMS:
        print(DIAGRAMS[key])


def prompt_positive_float(label: str) -> float:
    while True:
        try:
            raw = input(f"Ingrese {label} (> 0): ").strip().replace(",", ".")
            value = float(raw)
            if value > 0:
                return value
            print("  [!] El valor debe ser mayor que 0.")
        except ValueError:
            print("  [!] Entrada numérica no válida.")


def prompt_non_negative_float(label: str) -> float:
    while True:
        try:
            raw = input(f"Ingrese {label} (>= 0): ").strip().replace(",", ".")
            value = float(raw)
            if value >= 0:
                return value
            print("  [!] El valor no puede ser negativo.")
        except ValueError:
            print("  [!] Entrada numérica no válida.")


def calcular_cuadrado(lado: float) -> Dict[str, float]:
    return {"perimetro": 4 * lado, "area": lado ** 2}


def calcular_rectangulo(base: float, altura: float) -> Dict[str, float]:
    return {"perimetro": 2 * (base + altura), "area": base * altura}


def calcular_triangulo(base: float, altura: float, l1: float, l2: float) -> Dict[str, float]:
    if not (base + l1 > l2 and base + l2 > l1 and l1 + l2 > base):
        raise ValueError("Los lados ingresados no cumplen la desigualdad triangular.")
    return {"perimetro": base + l1 + l2, "area": (base * altura) / 2}


def calcular_circulo(radio: float) -> Dict[str, float]:
    return {"perimetro": 2 * math.pi * radio, "area": math.pi * (radio ** 2)}


def calcular_rombo(lado: float, d_mayor: float, d_menor: float) -> Dict[str, float]:
    if d_menor > d_mayor:
        raise ValueError("La diagonal mayor (D) debe ser mayor o igual que la diagonal menor (d).")
    return {"perimetro": 4 * lado, "area": (d_mayor * d_menor) / 2}


def calcular_trapecio(
    b_mayor: float, b_menor: float, altura: float, l1: float, l2: float
) -> Dict[str, float]:
    if b_mayor <= b_menor:
        raise ValueError("La base mayor (B) debe ser estrictamente mayor que la base menor (b).")
    if l1 < altura or l2 < altura:
        raise ValueError("Los lados laterales (l1, l2) no pueden ser menores que la altura (h).")
    return {
        "perimetro": b_mayor + b_menor + l1 + l2,
        "area": ((b_mayor + b_menor) * altura) / 2,
    }


def calcular_romboide(base: float, altura: float, lado: float) -> Dict[str, float]:
    if lado < altura:
        raise ValueError("El lado oblicuo (a) no puede ser menor que la altura (h).")
    return {"perimetro": 2 * (base + lado), "area": base * altura}


def calcular_poligono_regular(n: int, lado: float) -> Dict[str, float]:
    perimetro = n * lado
    apotema = lado / (2 * math.tan(math.pi / n))
    area = (perimetro * apotema) / 2
    return {"perimetro": perimetro, "apotema": apotema, "area": area}


def calcular_semicirculo(radio: float) -> Dict[str, float]:
    return {
        "perimetro": radio * (math.pi + 2),
        "area": (math.pi * (radio ** 2)) / 2,
    }


def calcular_ovalo(a: float, b: float) -> Dict[str, float]:
    if b > a:
        raise ValueError("El semieje mayor (a) debe ser mayor o igual que el semieje menor (b).")
    h = ((a - b) ** 2) / ((a + b) ** 2)
    perimetro = math.pi * (a + b) * (1 + (3 * h) / (10 + math.sqrt(4 - 3 * h)))
    return {"perimetro": perimetro, "area": math.pi * a * b}


def calcular_corazon(radio: float) -> Dict[str, float]:
    return {
        "perimetro": 2 * radio * (math.pi + 2),
        "area": (radio ** 2) * (math.pi + 4),
    }


def calcular_estrella(n_puntas: int, r_ext: float, r_int: float) -> Dict[str, float]:
    if r_int >= r_ext:
        raise ValueError("El radio exterior (R) debe ser estrictamente mayor que el interior (r).")
    ang = math.pi / n_puntas
    lado = math.sqrt((r_ext ** 2) + (r_int ** 2) - 2 * r_ext * r_int * math.cos(ang))
    return {
        "perimetro": 2 * n_puntas * lado,
        "area": n_puntas * r_ext * r_int * math.sin(ang),
    }


def calcular_cubo(arista: float) -> Dict[str, float]:
    return {"volumen": arista ** 3, "area_superficial": 6 * (arista ** 2)}


def calcular_prisma(largo: float, ancho: float, altura: float) -> Dict[str, float]:
    return {
        "volumen": largo * ancho * altura,
        "area_superficial": 2 * (largo * ancho + largo * altura + ancho * altura),
    }


def calcular_cilindro(radio: float, altura: float) -> Dict[str, float]:
    return {
        "volumen": math.pi * (radio ** 2) * altura,
        "area_superficial": 2 * math.pi * radio * (radio + altura),
    }


def calcular_esfera(radio: float) -> Dict[str, float]:
    return {
        "volumen": (4 / 3) * math.pi * (radio ** 3),
        "area_superficial": 4 * math.pi * (radio ** 2),
    }


def calcular_cono(radio: float, altura: float) -> Dict[str, float]:
    generatriz = math.hypot(radio, altura)
    return {
        "volumen": (math.pi * (radio ** 2) * altura) / 3,
        "area_superficial": math.pi * radio * (radio + generatriz),
    }


def calcular_piramide(largo: float, ancho: float, altura: float) -> Dict[str, float]:
    apotema_l = math.hypot(ancho / 2, altura)
    apotema_a = math.hypot(largo / 2, altura)
    area_base = largo * ancho
    area_lateral = largo * apotema_l + ancho * apotema_a
    return {
        "volumen": (area_base * altura) / 3,
        "area_superficial": area_base + area_lateral,
    }


def calcular_poliedro_regular(tipo: str, arista: float) -> Dict[str, float]:
    s5 = math.sqrt(5)
    factores = {
        "tetraedro": (math.sqrt(2) / 12, math.sqrt(3)),
        "octaedro": (math.sqrt(2) / 3, 2 * math.sqrt(3)),
        "dodecaedro": ((15 + 7 * s5) / 4, 3 * math.sqrt(25 + 10 * s5)),
        "icosaedro": ((5 * (3 + s5)) / 12, 5 * math.sqrt(3)),
    }
    if tipo not in factores:
        raise ValueError(f"Poliedro no soportado: {tipo}")
    fv, fa = factores[tipo]
    return {"volumen": fv * (arista ** 3), "area_superficial": fa * (arista ** 2)}


def calcular_solido_irregular(v_inicial: float, v_final: float) -> float:
    if v_final <= v_inicial:
        raise ValueError("El volumen final (Vf) debe ser mayor que el inicial (Vi).")
    return v_final - v_inicial


def calcular_prisma_irregular(area_base: float, altura: float) -> float:
    return area_base * altura


def calcular_piramide_irregular(area_base: float, altura: float) -> float:
    return (area_base * altura) / 3


def calcular_solido_compuesto(v1: float, v2: float, v_hueco: float) -> float:
    total = v1 + v2 - v_hueco
    if total <= 0:
        raise ValueError("El volumen neto (V1 + V2 - V_hueco) debe ser mayor que 0.")
    return total


def calcular_poliedro_irregular(
    area_inf: float, area_med: float, area_sup: float, altura: float
) -> float:
    return (altura / 6) * (area_inf + 4 * area_med + area_sup)


def menu_figuras_planas() -> None:
    print("\n--- Figuras Planas (Perímetro y Área) ---")
    print(
        "1. Cuadrado | 2. Rectángulo | 3. Triángulo | 4. Círculo | 5. Rombo\n"
        "6. Trapecio | 7. Romboide | 8. Pentágono | 9. Hexágono | 10. Heptágono\n"
        "11. Semicírculo | 12. Óvalo | 13. Corazón | 14. Estrella 5 puntas | 15. Estrella 6 puntas"
    )
    op = input("Seleccione una opción (1-15): ").strip()

    if op == "1":
        show_diagram("cuadrado")
        lado = prompt_positive_float("lado (l)")
        res = calcular_cuadrado(lado)
        print(f"Fórmulas: P = 4 * l | A = l^2")
        print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
    elif op == "2":
        show_diagram("rectangulo")
        base = prompt_positive_float("base (b)")
        altura = prompt_positive_float("altura (h)")
        res = calcular_rectangulo(base, altura)
        print("Fórmulas: P = 2*(b + h) | A = b * h")
        print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
    elif op == "3":
        show_diagram("triangulo")
        while True:
            base = prompt_positive_float("base (b)")
            altura = prompt_positive_float("altura (h)")
            l1 = prompt_positive_float("lado 1 (l1)")
            l2 = prompt_positive_float("lado 2 (l2)")
            try:
                res = calcular_triangulo(base, altura, l1, l2)
                print("Fórmulas: P = b + l1 + l2 | A = (b * h) / 2")
                print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    elif op == "4":
        show_diagram("circulo")
        radio = prompt_positive_float("radio (r)")
        res = calcular_circulo(radio)
        print("Fórmulas: P = 2 * pi * r | A = pi * r^2")
        print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
    elif op == "5":
        show_diagram("rombo")
        while True:
            lado = prompt_positive_float("lado (l)")
            d_mayor = prompt_positive_float("diagonal mayor (D)")
            d_menor = prompt_positive_float("diagonal menor (d)")
            try:
                res = calcular_rombo(lado, d_mayor, d_menor)
                print("Fórmulas: P = 4 * l | A = (D * d) / 2")
                print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    elif op == "6":
        show_diagram("trapecio")
        while True:
            b_mayor = prompt_positive_float("base mayor (B)")
            b_menor = prompt_positive_float("base menor (b)")
            altura = prompt_positive_float("altura (h)")
            l1 = prompt_positive_float("lado 1 (l1)")
            l2 = prompt_positive_float("lado 2 (l2)")
            try:
                res = calcular_trapecio(b_mayor, b_menor, altura, l1, l2)
                print("Fórmulas: P = B + b + l1 + l2 | A = ((B + b) * h) / 2")
                print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    elif op == "7":
        show_diagram("romboide")
        while True:
            base = prompt_positive_float("base (b)")
            altura = prompt_positive_float("altura (h)")
            lado = prompt_positive_float("lado oblicuo (a)")
            try:
                res = calcular_romboide(base, altura, lado)
                print("Fórmulas: P = 2 * (b + a) | A = b * h")
                print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    elif op in ("8", "9", "10"):
        poligonos = {"8": ("pentagono", 5), "9": ("hexagono", 6), "10": ("heptagono", 7)}
        diag_key, lados_n = poligonos[op]
        show_diagram(diag_key)
        lado = prompt_positive_float("lado (l)")
        res = calcular_poligono_regular(lados_n, lado)
        print(f"Fórmulas: P = {lados_n} * l | ap = l / (2*tan(pi/{lados_n})) | A = (P * ap) / 2")
        print(
            f"Perímetro = {res['perimetro']:.4f} | Apotema = {res['apotema']:.4f} | "
            f"Área = {res['area']:.4f}"
        )
    elif op == "11":
        show_diagram("semicirculo")
        radio = prompt_positive_float("radio (r)")
        res = calcular_semicirculo(radio)
        print("Fórmulas: P = r*(pi + 2) | A = (pi * r^2) / 2")
        print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
    elif op == "12":
        show_diagram("ovalo")
        while True:
            a = prompt_positive_float("semieje mayor (a)")
            b = prompt_positive_float("semieje menor (b)")
            try:
                res = calcular_ovalo(a, b)
                print("Fórmulas: P ≈ Ramanujan(a, b) | A = pi * a * b")
                print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    elif op == "13":
        show_diagram("corazon")
        radio = prompt_positive_float("radio de lóbulo (r)")
        res = calcular_corazon(radio)
        print("Fórmulas: P = 2*r*(pi + 2) | A = r^2*(pi + 4)")
        print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
    elif op in ("14", "15"):
        n_puntas = 5 if op == "14" else 6
        show_diagram("estrella5" if n_puntas == 5 else "estrella6")
        while True:
            r_ext = prompt_positive_float("radio exterior (R)")
            r_int = prompt_positive_float("radio interior (r)")
            try:
                res = calcular_estrella(n_puntas, r_ext, r_int)
                print(f"Fórmulas: P = {2*n_puntas}*lado | A = {n_puntas}*R*r*sin(pi/{n_puntas})")
                print(f"Perímetro = {res['perimetro']:.4f} | Área = {res['area']:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    else:
        print("  [!] Opción no válida.")


def menu_solidos_regulares() -> None:
    print("\n--- Sólidos Regulares (Volumen y Área Superficial) ---")
    print(
        "1. Cubo | 2. Prisma rectangular | 3. Cilindro | 4. Esfera | 5. Cono\n"
        "6. Pirámide | 7. Tetraedro regular | 8. Octaedro regular\n"
        "9. Dodecaedro regular | 10. Icosaedro regular"
    )
    op = input("Seleccione una opción (1-10): ").strip()

    if op == "1":
        show_diagram("cubo")
        arista = prompt_positive_float("arista (a)")
        res = calcular_cubo(arista)
        print("Fórmulas: V = a^3 | As = 6 * a^2")
        print(f"Volumen = {res['volumen']:.4f} | Área superficial = {res['area_superficial']:.4f}")
    elif op == "2":
        show_diagram("prisma")
        largo = prompt_positive_float("largo (l)")
        ancho = prompt_positive_float("ancho (a)")
        altura = prompt_positive_float("altura (h)")
        res = calcular_prisma(largo, ancho, altura)
        print("Fórmulas: V = l * a * h | As = 2*(l*a + l*h + a*h)")
        print(f"Volumen = {res['volumen']:.4f} | Área superficial = {res['area_superficial']:.4f}")
    elif op == "3":
        show_diagram("cilindro")
        radio = prompt_positive_float("radio (r)")
        altura = prompt_positive_float("altura (h)")
        res = calcular_cilindro(radio, altura)
        print("Fórmulas: V = pi * r^2 * h | As = 2 * pi * r * (r + h)")
        print(f"Volumen = {res['volumen']:.4f} | Área superficial = {res['area_superficial']:.4f}")
    elif op == "4":
        show_diagram("esfera")
        radio = prompt_positive_float("radio (r)")
        res = calcular_esfera(radio)
        print("Fórmulas: V = (4/3) * pi * r^3 | As = 4 * pi * r^2")
        print(f"Volumen = {res['volumen']:.4f} | Área superficial = {res['area_superficial']:.4f}")
    elif op == "5":
        show_diagram("cono")
        radio = prompt_positive_float("radio (r)")
        altura = prompt_positive_float("altura (h)")
        res = calcular_cono(radio, altura)
        print("Fórmulas: V = (pi * r^2 * h) / 3 | As = pi * r * (r + g)")
        print(f"Volumen = {res['volumen']:.4f} | Área superficial = {res['area_superficial']:.4f}")
    elif op == "6":
        show_diagram("piramide")
        largo = prompt_positive_float("largo de base (l)")
        ancho = prompt_positive_float("ancho de base (a)")
        altura = prompt_positive_float("altura (h)")
        res = calcular_piramide(largo, ancho, altura)
        print("Fórmulas: V = (l * a * h) / 3 | As = Ab + Al")
        print(f"Volumen = {res['volumen']:.4f} | Área superficial = {res['area_superficial']:.4f}")
    elif op in ("7", "8", "9", "10"):
        poliedros = {
            "7": ("tetraedro", "V = (sqrt(2)/12)*a^3 | As = sqrt(3)*a^2"),
            "8": ("octaedro", "V = (sqrt(2)/3)*a^3 | As = 2*sqrt(3)*a^2"),
            "9": ("dodecaedro", "V = ((15 + 7*sqrt(5))/4)*a^3 | As = 3*sqrt(25 + 10*sqrt(5))*a^2"),
            "10": ("icosaedro", "V = (5*(3 + sqrt(5))/12)*a^3 | As = 5*sqrt(3)*a^2"),
        }
        pkey, formulas = poliedros[op]
        show_diagram(pkey)
        arista = prompt_positive_float("arista (a)")
        res = calcular_poliedro_regular(pkey, arista)
        print(f"Fórmulas: {formulas}")
        print(f"Volumen = {res['volumen']:.4f} | Área superficial = {res['area_superficial']:.4f}")
    else:
        print("  [!] Opción no válida.")


def menu_solido_irregular() -> None:
    print("\n--- Sólido Irregular (Métodos de Cálculo de Volumen) ---")
    print(
        "1. Desplazamiento (Arquímedes) | 2. Prisma irregular | 3. Pirámide irregular\n"
        "4. Sólido compuesto | 5. Poliedro irregular (Secciones / Prismatoide)"
    )
    op = input("Seleccione una opción (1-5): ").strip()

    if op == "1":
        show_diagram("irregular")
        print("Método: Sumergir el sólido en un fluido y medir el volumen desplazado (V = Vf - Vi).")
        while True:
            v_inicial = prompt_non_negative_float("volumen inicial (Vi)")
            v_final = prompt_non_negative_float("volumen final (Vf)")
            try:
                vol = calcular_solido_irregular(v_inicial, v_final)
                print(f"Fórmula: V = Vf - Vi = {v_final:.4f} - {v_inicial:.4f}")
                print(f"Volumen del sólido irregular = {vol:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    elif op == "2":
        show_diagram("prisma_irregular")
        ab = prompt_positive_float("área de la base irregular (Ab)")
        h = prompt_positive_float("altura (h)")
        print("Fórmula: V = Ab * h")
        print(f"Volumen = {calcular_prisma_irregular(ab, h):.4f}")
    elif op == "3":
        show_diagram("piramide_irregular")
        ab = prompt_positive_float("área de la base irregular (Ab)")
        h = prompt_positive_float("altura (h)")
        print("Fórmula: V = (Ab * h) / 3")
        print(f"Volumen = {calcular_piramide_irregular(ab, h):.4f}")
    elif op == "4":
        show_diagram("solido_compuesto")
        while True:
            v1 = prompt_positive_float("volumen componente 1 (V1)")
            v2 = prompt_non_negative_float("volumen componente 2 (V2)")
            vh = prompt_non_negative_float("volumen de huecos/recortes (Vh)")
            try:
                vol = calcular_solido_compuesto(v1, v2, vh)
                print("Fórmula: V = V1 + V2 - Vh")
                print(f"Volumen total compuesto = {vol:.4f}")
                break
            except ValueError as err:
                print(f"  [!] {err}")
    elif op == "5":
        show_diagram("poliedro_irregular")
        a1 = prompt_non_negative_float("área sección inferior (A1)")
        am = prompt_positive_float("área sección media (Am)")
        a2 = prompt_non_negative_float("área sección superior (A2)")
        h = prompt_positive_float("altura total (h)")
        print("Fórmula (Prismatoide): V = (h / 6) * (A1 + 4*Am + A2)")
        print(f"Volumen = {calcular_poliedro_irregular(a1, am, a2, h):.4f}")
    else:
        print("  [!] Opción no válida.")


def main() -> None:
    print("=== Calculadora Geométrica con Gráficas (GA2-240201528-AA4-EV01) ===")
    while True:
        print("\n1. Figuras planas | 2. Sólidos regulares | 3. Sólido irregular | 4. Salir")
        op = input("Elija una opción (1-4): ").strip()
        if op == "1":
            menu_figuras_planas()
        elif op == "2":
            menu_solidos_regulares()
        elif op == "3":
            menu_solido_irregular()
        elif op == "4":
            print("Programa finalizado.")
            break
        else:
            print("  [!] Seleccione entre 1 y 4.")


if __name__ == "__main__":
    main()
