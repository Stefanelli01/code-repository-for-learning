import math
import os
import random
import shutil
import sys
import time

if os.name == "nt":
    import msvcrt
else:
    import select
    import termios
    import tty

# Atributos de estilo
A_NORMAL = 0
A_BOLD = 1
A_DIM = 2

# Paleta ANSI 256 cores
PALETA = {
    1: 28,    # Verde pinheiro escuro
    2: 34,    # Verde esmeralda
    3: 40,    # Verde vivo
    4: 220,   # Dourado
    5: 226,   # Amarelo brilhante
    6: 208,   # Laranja quente
    7: 196,   # Vermelho natal
    8: 201,   # Magenta / pink
    9: 51,    # Ciano gelo
    10: 39,   # Azul celeste
    11: 141,  # Lilás / violeta
    12: 231,  # Branco puro
    13: 250,  # Prata (neve distante)
    14: 130,  # Marrom madeira
    15: 242,  # Cinza discreto (HUD)
    16: 245,  # Cinza fumaça
    17: 94,   # Marrom escuro (paredes)
    18: 214,  # Âmbar quente (janela / lampião)
    19: 22,   # Verde floresta bem escuro (fundo)
    20: 23,   # Verde azulado escuro (floresta distante)
    21: 237,  # Azul/cinza escuro (montanha)
    22: 240,  # Cinza montanha
    23: 48,   # Verde aurora boreal
    24: 44,   # Turquesa aurora boreal
    25: 99,   # Roxo aurora boreal
    26: 187,  # Amarelo lua suave
}

# Trenó + 2 renas (27 colunas fixas por linha)
TRENO_TOP = "   _            Y        Y "
TRENO_MID = " _/o\\__====___/|>===___/|>●"
TRENO_BOT_A = "`------'   /\\ /\\    /\\ /\\  "
TRENO_BOT_B = "`------'   // \\\\    // \\\\  "

# 1. Casinha isométrica principal (23 cols x 11 linhas)
CASA_LINHAS = [
    "             [=]       ",
    "            .´|`.      ",
    "          .´     `.    ",
    "        .´         `.  ",
    "       /´`.          `.",
    "     .´    `.        .´|",
    "   .´   ✿    `.    .´  |",
    " .´____________`..´    |",
    " |  ┌──┐  ___   |    .´ ",
    " |  │▓▓│  │·│   |  .´   ",
    " |__└──┘__│_│___|´      ",
]
CASA_LARGURA = 23
CASA_ALTURA = len(CASA_LINHAS)
CHAMINE_DX = 14
PORTA_DX = 11
CASA_LUZES = [
    (7, 2), (7, 5), (7, 8), (7, 11), (7, 14),
    (6, 17), (5, 19), (4, 21),
    (6, 4), (5, 6), (4, 8),
]

# 2. Chalé de dois andares da vila (19 cols x 10 linhas)
CHALE_LINHAS = [
    "          [=]      ",
    "        .´   `.    ",
    "      .´   ✿   `.  ",
    "    .´___________`.",
    "    |  ┌─┐   ┌─┐  |",
    "    |  │▓│   │▓│  |",
    "    |  └─┘   └─┘  |",
    "    |  ┌─┐  ___   |",
    "    |  │▓│  │·│   |",
    "    |__└─┘__│_│___|",
]
CHALE_LARGURA = 19
CHALE_ALTURA = len(CHALE_LINHAS)
CHALE_CHAMINE_DX = 11
CHALE_PORTA_DX = 13
CHALE_LUZES = [(3, 5), (3, 8), (3, 11), (3, 14), (3, 17), (2, 7), (2, 15)]

# 3. Capela / Torre natalina da vila (15 cols x 13 linhas)
CAPELA_LINHAS = [
    "       ✦       ",
    "      / \\      ",
    "     /   \\     ",
    "    /_____\\    ",
    "    |  ◉  |    ",
    "   .|_____|.   ",
    "  .´       `.  ",
    " .´    ✿    `. ",
    ".´___________`.",
    "|  ┌─┐   ┌─┐  |",
    "|  │▓│ _ │▓│  |",
    "|  └─┘│ │└─┘  |",
    "|_____│_│_____|",
]
CAPELA_LARGURA = 15
CAPELA_ALTURA = len(CAPELA_LINHAS)
CAPELA_PORTA_DX = 7
CAPELA_LUZES = [(8, 1), (8, 4), (8, 7), (8, 10), (8, 13), (3, 5), (3, 9)]

# Lua crescente (8 cols x 5 linhas)
LUA_LINHAS = [
    "   _..  ",
    " .´  ´  ",
    " |      ",
    " `.  .  ",
    "   `´   ",
]

MODOS_LUZ = ["Auto", "Onda Espiral", "Arco-íris", "Pisca Clássico", "Natal Quente"]
MODOS_NEVE = [("Leve", 50), ("Normal", 110), ("Nevasca", 210)]

CORES_ARCO_IRIS = [7, 6, 5, 3, 9, 10, 11, 8]
CORES_QUENTES = [7, 6, 4, 5, 12]
CORES_CACHECOL = [7, 9, 8, 4, 10, 3, 11]
FALAS_INTERACAO = [
    ("oi!", "oi!"),
    ("ho!", "✦"),
    ("♪", "♫"),
    ("♥", "♥"),
    ("...", "✦"),
    ("hi!", "hi!"),
]


def habilitar_ansi_windows():
    if os.name != "nt":
        return
    try:
        import ctypes
        from ctypes import wintypes

        kernel32 = ctypes.windll.kernel32
        kernel32.GetStdHandle.argtypes = [wintypes.DWORD]
        kernel32.GetStdHandle.restype = wintypes.HANDLE
        handle = kernel32.GetStdHandle(-11)
        mode = wintypes.DWORD()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        os.system("")


ANSI_CACHE = {}
for _cid, _fg in PALETA.items():
    ANSI_CACHE[(_cid, A_NORMAL)] = f"\033[0;38;5;{_fg}m"
    ANSI_CACHE[(_cid, A_BOLD)] = f"\033[0;1;38;5;{_fg}m"
    ANSI_CACHE[(_cid, A_DIM)] = f"\033[0;2;38;5;{_fg}m"


class Tela:
    def __init__(self, width, height):
        self.w = max(1, width)
        self.h = max(1, height)
        self.chars = [[" "] * self.w for _ in range(self.h)]
        self.styles = [[None] * self.w for _ in range(self.h)]

    def limpar(self):
        w = self.w
        self.chars = [[" "] * w for _ in range(self.h)]
        self.styles = [[None] * w for _ in range(self.h)]

    def addstr(self, y, x, texto, cor_id=0, attr=A_NORMAL):
        if y < 0 or y >= self.h:
            return
        if x < 0:
            texto = texto[-x:]
            x = 0
        if not texto or x >= self.w:
            return
        limite = self.w - x
        if y == self.h - 1:
            limite -= 1
        if limite <= 0:
            return
        row_c = self.chars[y]
        row_s = self.styles[y]
        estilo = (cor_id, attr) if cor_id else None
        for i, ch in enumerate(texto[:limite]):
            row_c[x + i] = ch
            row_s[x + i] = estilo

    def renderizar(self):
        partes = []
        append = partes.append
        ultimo_estilo = None
        h = self.h
        w = self.w
        cache = ANSI_CACHE
        for y in range(h):
            append(f"\033[{y + 1};1H")
            row_c = self.chars[y]
            row_s = self.styles[y]
            limite = w - 1 if y == h - 1 else w
            for x in range(limite):
                estilo = row_s[x]
                if estilo != ultimo_estilo:
                    append("\033[0m" if estilo is None else cache[estilo])
                    ultimo_estilo = estilo
                append(row_c[x])
        if ultimo_estilo is not None:
            append("\033[0m")
        sys.stdout.write("".join(partes))
        sys.stdout.flush()


class LeitorTeclado:
    def __init__(self):
        self.is_win = os.name == "nt"
        self.fd = None
        self.old_settings = None

    def __enter__(self):
        if not self.is_win:
            try:
                if sys.stdin.isatty():
                    self.fd = sys.stdin.fileno()
                    self.old_settings = termios.tcgetattr(self.fd)
                    tty.setcbreak(self.fd)
            except Exception:
                self.fd = None
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if not self.is_win and self.fd is not None and self.old_settings is not None:
            try:
                termios.tcsetattr(self.fd, termios.TCSADRAIN, self.old_settings)
            except Exception:
                pass

    def ler(self):
        if self.is_win:
            if msvcrt.kbhit():
                ch = msvcrt.getwch()
                if ch in ("\x00", "\xe0"):
                    if msvcrt.kbhit():
                        msvcrt.getwch()
                    return None
                return ch
            return None
        if self.fd is None:
            return None
        try:
            pronto, _, _ = select.select([sys.stdin], [], [], 0)
            if pronto:
                return sys.stdin.read(1)
        except Exception:
            return None
        return None


def construir_arvore(altura):
    linhas = []
    enfeites = []
    simbolos = ["●", "●", "◆", "○", "✦", "o"]

    for r in range(altura):
        barra = "/" if r % 2 == 1 else "\\"
        meio = "".join("_" if i % 2 == 0 else barra for i in range(2 * r + 1))
        linha = f"/{meio}\\"
        linhas.append(linha)

        if r >= 2:
            for c in range(2, len(linha) - 2):
                if linha[c] != "_" and random.random() < 0.28:
                    enfeites.append({
                        "r": r,
                        "c": c,
                        "char": random.choice(simbolos),
                        "fase": random.uniform(0, math.tau),
                        "cor_idx": random.randint(0, len(CORES_ARCO_IRIS) - 1),
                    })
    return linhas, enfeites


def criar_floco(max_y, max_x, topo=False):
    camada = random.choices([0, 1, 2], weights=[0.46, 0.34, 0.20])[0]
    if camada == 0:
        vel_y = random.uniform(0.14, 0.26)
        char = random.choice([".", "·"])
    elif camada == 1:
        vel_y = random.uniform(0.28, 0.45)
        char = random.choice(["°", "+"])
    else:
        vel_y = random.uniform(0.46, 0.72)
        char = random.choice(["*", "✧"])

    y = random.uniform(-2.0, 0.0) if topo else random.uniform(0, max(1, max_y - 1))
    x = random.uniform(0, max(1, max_x - 1))
    return [y, x, vel_y, random.uniform(0, math.tau), char, camada]


def criar_estrelas_fundo(max_y, max_x):
    qtd = max(35, (max_x * max_y) // 130)
    estrelas = []
    limite_y = max(3, int(max_y * 0.62))
    for _ in range(qtd):
        estrelas.append((
            random.randint(0, limite_y),
            random.randint(0, max(0, max_x - 1)),
            random.uniform(0, math.tau),
            random.choice([".", "·", "✧", "*"]),
        ))
    return estrelas


def criar_montanhas(max_x, chao_y):
    altura_max = max(5, min(15, chao_y // 3))
    fase1 = random.uniform(0, math.tau)
    fase2 = random.uniform(0, math.tau)
    alturas = []
    for x in range(max_x):
        onda = (
            0.50 * math.sin(x * 0.042 + fase1)
            + 0.30 * math.sin(x * 0.095 + fase2)
            + 0.20 * math.sin(x * 0.19 + 1.1)
        )
        h = int((onda + 1.0) * 0.5 * altura_max) + 2
        alturas.append(h)
    return alturas


def criar_floresta(max_x, chao_y):
    pinheiros = []
    x = 2
    while x < max_x - 2:
        h = random.randint(4, min(7, max(4, chao_y // 5)))
        pinheiros.append((0, x, h, random.random() < 0.55))
        x += random.randint(5, 9)

    x = 3
    while x < max_x - 3:
        h = random.randint(7, min(12, max(7, chao_y // 3)))
        pinheiros.append((1, x, h, random.random() < 0.70))
        x += random.randint(8, 14)

    return pinheiros


def criar_banco_neve(max_x):
    return [1 if random.random() < 0.72 else 2 for _ in range(max_x)]


def desenhar_aurora(tela, max_x, chao_y, frame):
    altura_aurora = max(4, min(10, chao_y // 4))
    chars = ["·", ":", "░", "▒"]
    cores = [23, 24, 9, 25]
    for x in range(0, max_x, 2):
        centro = (
            2.2
            + math.sin(x * 0.045 + frame * 0.045) * 2.2
            + math.cos(x * 0.09 - frame * 0.03) * 1.3
        )
        intensidade = (math.sin(x * 0.035 - frame * 0.035) + 1.0) * 0.5
        if intensidade < 0.25:
            continue
        for y in range(1, altura_aurora):
            dist = abs(y - centro)
            if dist < 2.6:
                nivel = (1.0 - dist / 2.6) * intensidade
                if nivel > 0.18:
                    idx_ch = min(len(chars) - 1, int(nivel * len(chars)))
                    cor = cores[int((x * 0.04 + y * 0.35 + frame * 0.05)) % len(cores)]
                    attr = A_NORMAL if nivel > 0.58 else A_DIM
                    tela.addstr(y, x, chars[idx_ch], cor, attr)


def desenhar_lua(tela, max_x):
    if max_x < 45:
        return
    lx = max_x - 14
    ly = 2
    for dy, linha in enumerate(LUA_LINHAS):
        for dx, ch in enumerate(linha):
            if ch != " ":
                tela.addstr(ly + dy, lx + dx, ch, 26, A_BOLD if dy in (1, 2) else A_NORMAL)


def desenhar_montanhas(tela, montanhas, chao_y):
    max_x = len(montanhas)
    for x in range(max_x):
        h = montanhas[x]
        topo_y = chao_y - h
        h_esq = montanhas[x - 1] if x > 0 else h
        h_dir = montanhas[x + 1] if x < max_x - 1 else h

        if h_dir > h:
            ch_borda = "/"
        elif h_esq > h:
            ch_borda = "\\"
        else:
            ch_borda = "^"

        nevado = h >= 6
        tela.addstr(topo_y, x, ch_borda, 13 if nevado else 22, A_DIM)
        for dy in range(1, h):
            y = topo_y + dy
            if nevado and dy <= 2 and (x + dy) % 3 != 0:
                tela.addstr(y, x, "·" if dy == 2 else ":", 13, A_DIM)
            elif (x + y * 3) % 7 == 0:
                tela.addstr(y, x, "·", 21, A_DIM)


def desenhar_pinheiro_fundo(tela, cx, chao_y, altura, camada, com_neve):
    cor_folha = 20 if camada == 0 else 19
    attr_folha = A_DIM if camada == 0 else A_NORMAL
    y_topo = chao_y - altura - 1

    tela.addstr(y_topo, cx, "^", 13 if com_neve else cor_folha, A_DIM if camada == 0 else A_NORMAL)

    for r in range(1, altura):
        y = y_topo + r
        largura = r // 2 + 1
        esq = cx - largura
        dir_ = cx + largura
        neve_topo = com_neve and r <= 2

        tela.addstr(y, esq, "/", 13 if neve_topo else cor_folha, attr_folha)
        tela.addstr(y, dir_, "\\", 13 if neve_topo else cor_folha, attr_folha)
        for mx in range(esq + 1, dir_):
            if (mx + r) % 2 == 0:
                ch = "_" if r == altura - 1 else ("^" if (mx + r) % 4 == 0 else "·")
                tela.addstr(y, mx, ch, cor_folha, A_DIM)

    tela.addstr(chao_y - 1, cx, "|", 17, A_DIM)


def desenhar_floresta(tela, pinheiros, chao_y):
    for camada in (0, 1):
        for p_camada, px, ph, com_neve in pinheiros:
            if p_camada == camada:
                desenhar_pinheiro_fundo(tela, px, chao_y, ph, camada, com_neve)


def desenhar_treno(tela, y, x, frame):
    rodas = TRENO_BOT_A if (frame // 3) % 2 == 0 else TRENO_BOT_B
    for dy, linha in enumerate((TRENO_TOP, TRENO_MID, rodas)):
        for dx, ch in enumerate(linha):
            if ch == " ":
                continue
            if dy == 1 and ch == "●":
                cor, attr = 7, A_BOLD if (frame // 2) % 2 == 0 else A_NORMAL
            elif dy == 1 and ch == "o":
                cor, attr = 7, A_BOLD
            elif dy == 0 and ch == "_":
                cor, attr = 12, A_BOLD
            elif ch in ("Y", "`", "-", "'"):
                cor, attr = 4, A_BOLD
            elif ch == "=":
                cor, attr = 5, A_NORMAL
            else:
                cor, attr = 14, A_BOLD
            tela.addstr(y + dy, x + dx, ch, cor, attr)


def cor_do_enfeite(enfeite, modo_ativo, frame):
    r, c = enfeite["r"], enfeite["c"]
    fase = enfeite["fase"]

    if modo_ativo == "Onda Espiral":
        onda = math.sin(r * 0.55 + c * 0.25 - frame * 0.35)
        cor_idx = int((r * 0.6 + c * 0.15 + frame * 0.22)) % len(CORES_ARCO_IRIS)
        cor = CORES_ARCO_IRIS[cor_idx]
        atrib = A_BOLD if onda > 0.25 else (A_NORMAL if onda > -0.45 else A_DIM)
        return cor, atrib

    if modo_ativo == "Arco-íris":
        idx = int(r * 0.45 + c * 0.2 - frame * 0.28) % len(CORES_ARCO_IRIS)
        brilho = math.sin(frame * 0.2 + fase)
        atrib = A_BOLD if brilho > -0.2 else A_NORMAL
        return CORES_ARCO_IRIS[idx], atrib

    if modo_ativo == "Natal Quente":
        idx = (enfeite["cor_idx"] + (frame // 10 if (r + c) % 2 == 0 else 0)) % len(CORES_QUENTES)
        pulso = math.sin(frame * 0.28 + fase)
        atrib = A_BOLD if pulso > 0.15 else (A_NORMAL if pulso > -0.5 else A_DIM)
        return CORES_QUENTES[idx], atrib

    pulso = math.sin(frame * 0.38 + fase * 2.0)
    cor = CORES_ARCO_IRIS[enfeite["cor_idx"]]
    if pulso > 0.65:
        return 12, A_BOLD
    if pulso > -0.1:
        return cor, A_BOLD
    return cor, A_DIM


def desenhar_presentes(tela, y_topo, centro_x, largura_arvore):
    presentes = [
        (-17, " __x__ ", "[==|==]", 9, 12),
        (-9,  " _v_ ",   "[=|=]",   7, 5),
        (4,   " _v_ ",   "[=|=]",   8, 12),
        (10,  " __x__ ", "[==|==]", 10, 4),
    ]
    if largura_arvore >= 45:
        presentes.extend([
            (-24, " _v_ ",   "[=|=]",   11, 5),
            (18,  " _v_ ",   "[=|=]",   3, 7),
        ])
    for dx, laco, caixa, cor_caixa, cor_fita in presentes:
        x_base = centro_x + dx
        for dy, linha in enumerate((laco, caixa)):
            for i, ch in enumerate(linha):
                if ch == " ":
                    continue
                cor = cor_fita if ch in ("v", "x", "|") else cor_caixa
                tela.addstr(y_topo + dy, x_base + i, ch, cor, A_BOLD)


def desenhar_lampiao(tela, x, chao_y, frame, brilho_extra=False):
    y_topo = chao_y - 5
    cintila = math.sin(frame * 0.25 + x)
    cor_luz = 5 if (brilho_extra or cintila > 0) else 18
    halo = "*" if brilho_extra else "·"
    attr_halo = A_BOLD if brilho_extra else A_DIM

    tela.addstr(y_topo, x - 1, halo, 4, attr_halo)
    tela.addstr(y_topo, x, "╻", 15, A_BOLD)
    tela.addstr(y_topo, x + 1, halo, 4, attr_halo)

    tela.addstr(y_topo + 1, x - 1, halo, cor_luz, attr_halo)
    tela.addstr(y_topo + 1, x, "◉", cor_luz, A_BOLD)
    tela.addstr(y_topo + 1, x + 1, halo, cor_luz, attr_halo)

    tela.addstr(y_topo + 2, x, "│", 15, A_NORMAL)
    tela.addstr(y_topo + 3, x, "│", 15, A_NORMAL)
    tela.addstr(y_topo + 4, x - 1, "_┴_", 15, A_DIM)


def desenhar_pilha_lenha(tela, x, chao_y):
    # Pequeno toco e pilha de lenha na borda para o lenhador
    tela.addstr(chao_y - 2, x, "≡", 14, A_BOLD)
    tela.addstr(chao_y - 1, x - 1, "≡≡≡", 14, A_NORMAL)


def desenhar_boneco_neve(tela, x, chao_y, frame):
    acena = (frame // 10) % 5 == 0
    y = chao_y - 5

    tela.addstr(y, x - 1, "___", 15, A_BOLD)
    tela.addstr(y + 1, x - 2, "_[___]_", 15, A_BOLD)
    tela.addstr(y + 2, x - 2, "(·", 12, A_BOLD)
    tela.addstr(y + 2, x, ">", 6, A_BOLD)
    tela.addstr(y + 2, x + 1, "·)", 12, A_BOLD)
    braco_esq = "\\" if acena else "/"
    braco_dir = "/" if acena else "\\"
    tela.addstr(y + 3, x - 3, braco_esq, 14, A_NORMAL)
    tela.addstr(y + 3, x - 2, "(", 12, A_BOLD)
    tela.addstr(y + 3, x - 1, "###", 7, A_BOLD)
    tela.addstr(y + 3, x + 2, ")", 12, A_BOLD)
    tela.addstr(y + 3, x + 3, braco_dir, 14, A_NORMAL)
    tela.addstr(y + 4, x - 3, "(  :  )", 12, A_BOLD)


def desenhar_casinha(tela, y_casa, x_casa, frame, porta_aberta, lareira_acesa):
    for dy in range(4, CASA_ALTURA):
        tela.addstr(y_casa + dy, x_casa + 1, " " * (CASA_LARGURA - 2), 0, A_NORMAL)

    for dy, linha in enumerate(CASA_LINHAS):
        for dx, ch in enumerate(linha):
            if ch == " ":
                continue
            if dy == 0 and ch in ("[", "=", "]"):
                cor, attr = 7 if ch == "=" else 14, A_BOLD
            elif dy <= 7 and ch in (".", "´", "`", "/"):
                cor, attr = 12, A_BOLD if dy <= 4 else A_NORMAL
            elif dy == 6 and ch == "✿":
                cor = 3 if (frame // 6) % 2 == 0 else 7
                attr = A_BOLD
            elif dy in (8, 9, 10) and 4 <= dx <= 7:
                if ch == "▓":
                    cintila = math.sin(frame * 0.35 + dx)
                    if lareira_acesa:
                        cor, attr = (5 if cintila > 0.2 else 18), A_BOLD
                    else:
                        cor, attr = 4, A_DIM
                else:
                    cor, attr = 14, A_NORMAL
            elif dy in (8, 9, 10) and 10 <= dx <= 12:
                if porta_aberta and dy in (9, 10) and dx == 11:
                    ch = "▒"
                    cor, attr = 18, A_BOLD
                elif ch == "·":
                    cor, attr = 4, A_BOLD
                else:
                    cor, attr = 14, A_BOLD
            elif dy >= 8 and dx >= 17:
                cor, attr = 17, A_DIM
            elif dy >= 5 and dx >= 21:
                cor, attr = 17, A_NORMAL
            else:
                cor, attr = 14, A_NORMAL

            tela.addstr(y_casa + dy, x_casa + dx, ch, cor, attr)

    for i, (dy, dx) in enumerate(CASA_LUZES):
        cor = CORES_ARCO_IRIS[(i + frame // 5) % len(CORES_ARCO_IRIS)]
        pulso = math.sin(frame * 0.32 + i * 0.9)
        if pulso > -0.15:
            tela.addstr(y_casa + dy, x_casa + dx, "•" if pulso > 0.35 else "·", cor, A_BOLD if pulso > 0.35 else A_NORMAL)


def desenhar_chale(tela, y_chale, x_chale, frame, porta_aberta, lareira_acesa):
    for dy in range(4, CHALE_ALTURA):
        tela.addstr(y_chale + dy, x_chale + 4, " " * 15, 0, A_NORMAL)

    for dy, linha in enumerate(CHALE_LINHAS):
        for dx, ch in enumerate(linha):
            if ch == " ":
                continue
            if dy == 0 and ch in ("[", "=", "]"):
                cor, attr = 7 if ch == "=" else 14, A_BOLD
            elif dy <= 3 and ch in (".", "´", "`", "_"):
                cor, attr = 12, A_BOLD if dy <= 2 else A_NORMAL
            elif dy == 2 and ch == "✿":
                cor, attr = (3 if (frame // 7) % 2 == 0 else 7), A_BOLD
            elif ch == "▓":
                cintila = math.sin(frame * 0.3 + dx + dy)
                if lareira_acesa:
                    cor, attr = (5 if cintila > 0.1 else 18), A_BOLD
                else:
                    cor, attr = 4, A_DIM
            elif porta_aberta and dy in (8, 9) and dx == CHALE_PORTA_DX:
                ch = "▒"
                cor, attr = 18, A_BOLD
            elif ch == "·":
                cor, attr = 4, A_BOLD
            else:
                cor, attr = 17, A_BOLD if dy >= 4 else A_NORMAL

            tela.addstr(y_chale + dy, x_chale + dx, ch, cor, attr)

    for i, (dy, dx) in enumerate(CHALE_LUZES):
        cor = CORES_QUENTES[(i + frame // 6) % len(CORES_QUENTES)]
        pulso = math.sin(frame * 0.28 + i * 1.1)
        if pulso > -0.1:
            tela.addstr(y_chale + dy, x_chale + dx, "•" if pulso > 0.35 else "·", cor, A_BOLD)


def desenhar_capela(tela, y_cap, x_cap, frame, porta_aberta):
    for dy in range(4, CAPELA_ALTURA):
        if dy <= 5:
            tela.addstr(y_cap + dy, x_cap + 4, " " * 7, 0, A_NORMAL)
        elif dy >= 9:
            tela.addstr(y_cap + dy, x_cap, " " * CAPELA_LARGURA, 0, A_NORMAL)

    for dy, linha in enumerate(CAPELA_LINHAS):
        for dx, ch in enumerate(linha):
            if ch == " ":
                continue
            if dy == 0 and ch == "✦":
                cor, attr = 5, A_BOLD if (frame // 4) % 2 == 0 else A_NORMAL
            elif dy <= 3 and ch in ("/", "\\", "_"):
                cor, attr = 12, A_BOLD
            elif dy == 4 and ch == "◉":
                cor, attr = 4, A_BOLD
            elif dy in (5, 6, 7, 8) and ch in (".", "´", "`", "_"):
                cor, attr = 12, A_NORMAL
            elif dy == 7 and ch == "✿":
                cor, attr = (3 if (frame // 5) % 2 == 0 else 7), A_BOLD
            elif ch == "▓":
                cintila = math.sin(frame * 0.25 + dx)
                cor, attr = (18 if cintila > 0 else 4), A_BOLD
            elif porta_aberta and dy in (11, 12) and dx == CAPELA_PORTA_DX:
                ch = "▒"
                cor, attr = 18, A_BOLD
            else:
                cor, attr = 13, A_NORMAL if dy >= 9 else A_DIM

            tela.addstr(y_cap + dy, x_cap + dx, ch, cor, attr)

    for i, (dy, dx) in enumerate(CAPELA_LUZES):
        cor = CORES_ARCO_IRIS[(i + frame // 5) % len(CORES_ARCO_IRIS)]
        if math.sin(frame * 0.3 + i) > 0:
            tela.addstr(y_cap + dy, x_cap + dx, "•", cor, A_BOLD)


def desenhar_fumaca(tela, particulas_fumaca):
    chars = ["o", "c", "~", "·", "."]
    for fy, fx, vida, max_vida, _ in particulas_fumaca:
        progresso = 1.0 - (vida / max_vida)
        idx = min(len(chars) - 1, int(progresso * len(chars)))
        cor = 13 if progresso < 0.35 else 16
        attr = A_NORMAL if progresso < 0.45 else A_DIM
        tela.addstr(int(fy), int(fx), chars[idx], cor, attr)


# ==============================================================================
# SISTEMA DE MORADORES, PROFISSÕES E INTERAÇÕES
# ==============================================================================

def criar_morador(profissao, layout, max_x):
    portas = layout["portas"]
    if not portas:
        return None

    # Escolhe casa de origem e destino conforme a profissão
    if profissao == "cafe":
        origem = "casa" if "casa" in portas else next(iter(portas))
        origem_x = portas[origem]
        alvos = [layout["destino_cafe_x"]]
        item = "cafe"
        cor_calca = 10
        vel = 0.34

    elif profissao == "lenhador":
        origem = "chale" if "chale" in portas else next(iter(portas))
        origem_x = portas[origem]
        alvos = [layout["lenha_x"]]
        item = "machado"
        cor_calca = 14
        vel = 0.32

    elif profissao == "zelador":
        origem = "capela" if "capela" in portas else ("chale" if "chale" in portas else next(iter(portas)))
        origem_x = portas[origem]
        lampioes = layout["lampioes"]
        if not lampioes:
            return None
        escolhidos = random.sample(lampioes, k=min(2, len(lampioes)))
        escolhidos.sort(key=lambda lx: abs(lx - origem_x))
        alvos = escolhidos
        item = "tocha"
        cor_calca = 15
        vel = 0.36

    elif profissao == "entregador":
        origem = random.choice(list(portas.keys()))
        origem_x = portas[origem]
        destinos_possiveis = [layout["destino_cafe_x"] + 2]
        for nome_p, px in portas.items():
            if nome_p != origem:
                destinos_possiveis.append(px)
        alvos = [random.choice(destinos_possiveis)]
        item = "presente"
        cor_calca = 7
        vel = 0.38

    elif profissao == "varredor":
        origem = "casa" if "casa" in portas else next(iter(portas))
        origem_x = portas[origem]
        p1 = max(4, min(max_x - 5, origem_x + random.choice([-12, 10])))
        p2 = max(4, min(max_x - 5, p1 + random.choice([-8, 8])))
        alvos = [p1, p2]
        item = "pa"
        cor_calca = 9
        vel = 0.30

    else:  # "coral"
        origem = "capela" if "capela" in portas else next(iter(portas))
        origem_x = portas[origem]
        alvo_canto = layout["destino_cafe_x"] - random.randint(2, 6)
        alvos = [max(4, min(max_x - 5, alvo_canto))]
        item = "partitura"
        cor_calca = 11
        vel = 0.30

    alvos = [max(3, min(max_x - 4, int(a))) for a in alvos]
    alvo_inicial = alvos[0]
    direcao = 1 if alvo_inicial >= origem_x else -1

    return {
        "profissao": profissao,
        "casa_origem": origem,
        "origem_x": float(origem_x),
        "x": float(origem_x),
        "alvos": alvos,
        "dir": direcao,
        "estado": "saindo",
        "estado_anterior": "indo",
        "timer": 7,
        "passo": 0.0,
        "vel": vel,
        "item": item,
        "cor_cachecol": random.choice(CORES_CACHECOL),
        "cor_calca": cor_calca,
        "interacao_cd": 25,
        "fala": "",
        "goles": random.randint(1, 2),
        "sub_estado": "",
    }


def spawn_morador_aleatorio(moradores, layout, max_x, profissao_forcada=None):
    limite = 4 if max_x >= 135 else (2 if max_x >= 80 else 0)
    if len(moradores) >= limite and profissao_forcada is None:
        return

    ativas = {m["profissao"] for m in moradores}
    if profissao_forcada is not None:
        if profissao_forcada in ativas:
            return
        m = criar_morador(profissao_forcada, layout, max_x)
        if m:
            moradores.append(m)
        return

    candidatas = ["cafe", "lenhador", "zelador", "entregador", "varredor", "coral"]
    disponiveis = [p for p in candidatas if p not in ativas]
    if not disponiveis:
        return
    random.shuffle(disponiveis)
    for prof in disponiveis:
        m = criar_morador(prof, layout, max_x)
        if m:
            moradores.append(m)
            return


def atualizar_moradores(moradores, layout, chao_y, frame, particulas_acao, banco_neve, lamp_boost, eventos_out):
    portas_abertas = {"casa": False, "chale": False, "capela": False}

    # 1. Detecta encontros entre moradores para interação
    for i in range(len(moradores)):
        m1 = moradores[i]
        if m1["estado"] not in ("indo", "voltando") or m1["interacao_cd"] > 0:
            continue
        for j in range(i + 1, len(moradores)):
            m2 = moradores[j]
            if m2["estado"] not in ("indo", "voltando") or m2["interacao_cd"] > 0:
                continue
            if abs(m1["x"] - m2["x"]) <= 4.2 and random.random() < 0.35:
                f1, f2 = random.choice(FALAS_INTERACAO)
                duracao = random.randint(18, 28)
                for m, outro, fala in ((m1, m2, f1), (m2, m1, f2)):
                    m["estado_anterior"] = m["estado"]
                    m["estado"] = "conversando"
                    m["timer"] = duracao
                    m["fala"] = fala
                    m["dir"] = 1 if outro["x"] >= m["x"] else -1
                    m["interacao_cd"] = 95
                break

    # 2. Atualiza máquina de estados de cada morador
    ativos = []
    for m in moradores:
        if m["interacao_cd"] > 0:
            m["interacao_cd"] -= 1

        estado = m["estado"]
        prof = m["profissao"]

        if estado == "saindo":
            portas_abertas[m["casa_origem"]] = True
            m["timer"] -= 1
            if m["timer"] <= 0:
                m["estado"] = "indo"

        elif estado == "conversando":
            m["timer"] -= 1
            if m["timer"] <= 0:
                m["estado"] = m["estado_anterior"]
                m["fala"] = ""

        elif estado == "indo":
            alvo = m["alvos"][0]
            dx = alvo - m["x"]
            m["dir"] = 1 if dx >= 0 else -1
            if abs(dx) <= m["vel"]:
                m["x"] = float(alvo)
                m["estado"] = "trabalhando"
                if prof == "cafe":
                    m["dir"] = 1
                    m["sub_estado"] = "olhando"
                    m["timer"] = random.randint(24, 38)
                elif prof == "lenhador":
                    m["dir"] = 1 if layout["lenha_x"] >= m["x"] else -1
                    m["timer"] = 34
                elif prof == "zelador":
                    m["timer"] = 22
                elif prof == "entregador":
                    m["timer"] = 18
                elif prof == "varredor":
                    m["timer"] = 26
                elif prof == "coral":
                    m["dir"] = 1
                    m["timer"] = random.randint(48, 72)
            else:
                m["x"] += m["dir"] * m["vel"]
                m["passo"] += m["vel"]

        elif estado == "trabalhando":
            m["timer"] -= 1
            bx = int(round(m["x"]))

            if prof == "cafe":
                if m["timer"] <= 0:
                    if m["sub_estado"] == "olhando" and m["goles"] > 0:
                        m["sub_estado"] = "gole"
                        m["timer"] = 14
                        m["goles"] -= 1
                    elif m["sub_estado"] == "gole":
                        m["sub_estado"] = "olhando"
                        m["timer"] = random.randint(20, 32)
                    else:
                        m["alvos"].pop(0)
                        m["estado"] = "voltando"

            elif prof == "lenhador":
                # Lascas de madeira voando a cada golpe do machado
                if m["timer"] % 7 == 0:
                    for _ in range(2):
                        particulas_acao.append([
                            float(chao_y - 2),
                            float(bx + m["dir"] * 2),
                            random.uniform(-0.35, -0.15),
                            random.uniform(-0.35, 0.35),
                            random.randint(8, 14),
                            random.choice(["·", "'", ","]),
                            14,
                            A_BOLD,
                        ])
                if m["timer"] <= 0:
                    m["item"] = "lenha"
                    m["alvos"].pop(0)
                    m["estado"] = "voltando"

            elif prof == "zelador":
                # Faíscas douradas acendendo o lampião
                alvo_lamp = m["alvos"][0]
                lamp_boost[alvo_lamp] = frame + 110
                if m["timer"] % 5 == 0:
                    particulas_acao.append([
                        float(chao_y - 4),
                        float(alvo_lamp + random.choice([-1, 0, 1])),
                        random.uniform(-0.22, -0.08),
                        random.uniform(-0.18, 0.18),
                        random.randint(8, 14),
                        random.choice(["✦", "*", "·"]),
                        5,
                        A_BOLD,
                    ])
                if m["timer"] <= 0:
                    m["alvos"].pop(0)
                    m["estado"] = "indo" if m["alvos"] else "voltando"

            elif prof == "entregador":
                if m["timer"] == 8:
                    m["item"] = "nada"
                    particulas_acao.append([
                        float(chao_y - 3),
                        float(bx + m["dir"]),
                        -0.18,
                        0.0,
                        14,
                        "✦",
                        5,
                        A_BOLD,
                    ])
                if m["timer"] <= 0:
                    m["alvos"].pop(0)
                    m["estado"] = "voltando"

            elif prof == "varredor":
                # Varre a neve do chão e joga flocos para cima
                if m["timer"] % 5 == 0:
                    for ox in range(-2, 3):
                        ix = bx + ox
                        if 0 <= ix < len(banco_neve) and banco_neve[ix] > 0:
                            banco_neve[ix] = max(0, banco_neve[ix] - 1)
                    particulas_acao.append([
                        float(chao_y - 1),
                        float(bx + m["dir"] * 2),
                        random.uniform(-0.35, -0.18),
                        m["dir"] * random.uniform(0.15, 0.45),
                        random.randint(8, 13),
                        random.choice(["*", "·", "°"]),
                        12,
                        A_BOLD,
                    ])
                if m["timer"] <= 0:
                    m["alvos"].pop(0)
                    m["estado"] = "indo" if m["alvos"] else "voltando"

            elif prof == "coral":
                # Notas musicais flutuando para o céu
                if m["timer"] % 9 == 0:
                    particulas_acao.append([
                        float(chao_y - 4),
                        float(bx + random.choice([-1, 0, 1])),
                        -0.20,
                        random.uniform(-0.12, 0.12),
                        random.randint(14, 22),
                        random.choice(["♪", "♫", "♩"]),
                        random.choice([5, 9, 8, 4]),
                        A_BOLD,
                    ])
                if m["timer"] <= 0:
                    m["alvos"].pop(0)
                    m["estado"] = "voltando"

        elif estado == "voltando":
            dx = m["origem_x"] - m["x"]
            m["dir"] = 1 if dx >= 0 else -1
            if abs(dx) <= m["vel"]:
                m["x"] = m["origem_x"]
                m["estado"] = "entrando"
                m["timer"] = 7
            else:
                m["x"] += m["dir"] * m["vel"]
                m["passo"] += m["vel"]

        elif estado == "entrando":
            portas_abertas[m["casa_origem"]] = True
            m["timer"] -= 1
            if m["timer"] <= 0:
                if prof == "lenhador":
                    eventos_out["abasteceu_chale"] = True
                continue  # Remove morador (entrou em casa)

        ativos.append(m)

    moradores[:] = ativos
    return portas_abertas


def desenhar_morador(tela, m, chao_y, frame):
    estado = m["estado"]
    if estado in ("saindo", "entrando") and m["timer"] > 4:
        return

    bx = int(round(m["x"]))
    d = m["dir"]  # 1 = direita, -1 = esquerda
    y_pes = chao_y - 1
    y_corpo = chao_y - 2
    y_cabeca = chao_y - 3
    y_balao = chao_y - 4
    cor_c = m["cor_cachecol"]
    cor_calca = m["cor_calca"]
    prof = m["profissao"]
    item = m["item"]

    andando = estado in ("indo", "voltando")
    passo_idx = int(m["passo"] * 1.4) % 4
    balanco = "~" if (frame // 3) % 2 == 0 else "-"
    vapor = "~" if (frame // 4) % 2 == 0 else "'"

    # Cabeça
    tela.addstr(y_cabeca, bx, "o", 12, A_BOLD)

    # Corpo + cachecol (esvoaça atrás quando anda)
    tela.addstr(y_corpo, bx, "#", cor_c, A_BOLD)
    if andando:
        tela.addstr(y_corpo, bx - d, balanco, cor_c, A_BOLD)
    else:
        tela.addstr(y_corpo, bx - d, "/" if d == 1 else "\\", cor_c, A_BOLD)

    # Pernas
    if andando:
        pernas = (["/\\", "|\\", "||", "/|"] if d == 1 else ["\\/", "/|", "||", "\\|"])[passo_idx]
        tela.addstr(y_pes, bx if d == 1 else bx - 1, pernas, cor_calca, A_BOLD)
    else:
        tela.addstr(y_pes, bx, "||", cor_calca, A_BOLD)

    # Ferramenta / item na mão e animações de trabalho
    if estado == "conversando":
        # Acena com a mão e mostra balãozinho de fala
        mao = "/" if (frame // 3) % 2 == 0 else "─"
        tela.addstr(y_corpo, bx + d, mao, 12, A_NORMAL)
        if m["fala"]:
            tela.addstr(y_balao, bx - len(m["fala"]) // 2, m["fala"], 5 if m["fala"] != "♥" else 7, A_BOLD)
        return

    if item == "cafe":
        if estado == "trabalhando" and m["sub_estado"] == "gole":
            tela.addstr(y_cabeca, bx + d, "∪", 14, A_BOLD)
            tela.addstr(y_balao, bx + d, "'", 13, A_DIM)
        else:
            tela.addstr(y_corpo, bx + d, "─", 12, A_NORMAL)
            tela.addstr(y_corpo, bx + 2 * d, "∪", 14, A_BOLD)
            tela.addstr(y_cabeca, bx + 2 * d, vapor, 13, A_DIM)
            if estado == "trabalhando" and (frame // 5) % 3 == 0:
                tela.addstr(y_balao, bx + d, "✦" if (frame // 10) % 2 == 0 else "♥", 5 if (frame // 10) % 2 == 0 else 7, A_BOLD)

    elif item == "machado":
        if estado == "trabalhando" and (frame // 3) % 2 == 0:
            # Machado erguido
            tela.addstr(y_cabeca, bx + d, "¶", 13, A_BOLD)
            tela.addstr(y_corpo, bx + d, "/", 14, A_NORMAL)
        else:
            tela.addstr(y_corpo, bx + d, "─", 14, A_NORMAL)
            tela.addstr(y_corpo, bx + 2 * d, "¶", 13, A_BOLD)

    elif item == "lenha":
        # Carregando toras de madeira de volta para o chalé
        tela.addstr(y_corpo, bx + d, "≡", 14, A_BOLD)
        tela.addstr(y_cabeca, bx + d, "≡", 14, A_NORMAL)

    elif item == "tocha":
        chama = "*" if (frame // 2) % 2 == 0 else "✦"
        tela.addstr(y_corpo, bx + d, "/" if d == 1 else "\\", 14, A_NORMAL)
        tela.addstr(y_cabeca, bx + 2 * d, chama, 6 if (frame // 2) % 2 == 0 else 5, A_BOLD)

    elif item == "presente":
        tela.addstr(y_corpo, bx + d, "⊞", 7, A_BOLD)

    elif item == "pa":
        if estado == "trabalhando" and (frame // 3) % 2 == 0:
            tela.addstr(y_corpo, bx + d, "─", 14, A_NORMAL)
            tela.addstr(y_pes, bx + 2 * d, "]", 13, A_BOLD)
        else:
            tela.addstr(y_corpo, bx + d, "\\" if d == 1 else "/", 14, A_NORMAL)
            tela.addstr(y_corpo, bx + 2 * d, "]", 13, A_BOLD)

    elif item == "partitura":
        tela.addstr(y_corpo, bx + d, "▫", 12, A_BOLD)
        if estado == "trabalhando":
            tela.addstr(y_balao, bx, "♪" if (frame // 4) % 2 == 0 else "♫", 5, A_BOLD)


def atualizar_particulas_acao(particulas):
    novas = []
    for py, px, dy, dx, vida, ch, cor, attr in particulas:
        py += dy
        px += dx
        vida -= 1
        if vida > 0 and py >= 0:
            novas.append([py, px, dy, dx, vida, ch, cor, attr])
    particulas[:] = novas


def desenhar_particulas_acao(tela, particulas):
    for py, px, _, _, vida, ch, cor, attr in particulas:
        tela.addstr(int(py), int(px), ch, cor, attr if vida > 4 else A_DIM)


# ==============================================================================
# LAYOUT E LOOP PRINCIPAL
# ==============================================================================

def calcular_altura_arvore(max_x, chao_y):
    por_altura = max(8, min(28, chao_y - 11))
    por_largura = max(8, (max_x - 10) // 4 if max_x >= 120 else (max_x - 6) // 2)
    return min(por_altura, por_largura)


def calcular_layout(max_x, largura_arvore):
    meia_arvore = max(largura_arvore // 2, 18)

    if max_x >= 135:
        arvore_x = int(max_x * 0.63)
        espaco_passeio = min(18, max(10, max_x // 13))
        casa_x = arvore_x - meia_arvore - espaco_passeio - CASA_LARGURA
        chale_x = casa_x - CHALE_LARGURA - 4
        capela_x = chale_x - CAPELA_LARGURA - 5

        if capela_x < 4:
            desloc = 4 - capela_x
            capela_x += desloc
            chale_x += desloc
            casa_x += desloc
            arvore_x = min(max_x - meia_arvore - 5, arvore_x + desloc)

        portas = {
            "casa": casa_x + PORTA_DX,
            "chale": chale_x + CHALE_PORTA_DX,
            "capela": capela_x + CAPELA_PORTA_DX,
        }
        destino_cafe_x = max(portas["casa"] + 8, arvore_x - meia_arvore - 4)
        boneco_neve_x = arvore_x + meia_arvore + min(14, max(7, (max_x - (arvore_x + meia_arvore)) // 3))
        if boneco_neve_x + 5 >= max_x:
            boneco_neve_x = None

        lenha_x = max(3, capela_x - 3) if capela_x >= 6 else min(max_x - 4, arvore_x + meia_arvore + 4)

        lampioes = [
            chale_x - 2,
            casa_x - 2,
            (casa_x + CASA_LARGURA + arvore_x - meia_arvore) // 2,
        ]
        if boneco_neve_x is not None:
            lampioes.append(boneco_neve_x - 5)

        return {
            "arvore_x": arvore_x,
            "casa_x": casa_x,
            "chale_x": chale_x,
            "capela_x": capela_x,
            "portas": portas,
            "destino_cafe_x": destino_cafe_x,
            "lenha_x": lenha_x,
            "boneco_neve_x": boneco_neve_x,
            "lampioes": [lx for lx in lampioes if 2 < lx < max_x - 3],
        }

    if max_x >= 80:
        arvore_x = int(max_x * 0.64)
        casa_x = max(3, arvore_x - meia_arvore - 10 - CASA_LARGURA)
        chale_x = casa_x - CHALE_LARGURA - 3 if casa_x >= CHALE_LARGURA + 6 else None
        portas = {"casa": casa_x + PORTA_DX}
        if chale_x is not None:
            portas["chale"] = chale_x + CHALE_PORTA_DX
        destino_cafe_x = max(portas["casa"] + 7, arvore_x - meia_arvore - 4)
        lenha_x = max(3, (chale_x if chale_x is not None else casa_x) - 2)
        return {
            "arvore_x": arvore_x,
            "casa_x": casa_x,
            "chale_x": chale_x,
            "capela_x": None,
            "portas": portas,
            "destino_cafe_x": destino_cafe_x,
            "lenha_x": lenha_x,
            "boneco_neve_x": None,
            "lampioes": [casa_x - 2] if casa_x > 4 else [],
        }

    return {
        "arvore_x": max_x // 2,
        "casa_x": None,
        "chale_x": None,
        "capela_x": None,
        "portas": {},
        "destino_cafe_x": max_x // 2,
        "lenha_x": 3,
        "boneco_neve_x": None,
        "lampioes": [],
    }


def ajustar_neve(neve, modo_neve_idx, max_y, max_x):
    alvo = MODOS_NEVE[modo_neve_idx][1]
    while len(neve) < alvo:
        neve.append(criar_floco(max_y, max_x, topo=True))
    if len(neve) > alvo:
        del neve[alvo:]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    habilitar_ansi_windows()

    max_x, max_y = shutil.get_terminal_size(fallback=(140, 40))
    tela = Tela(max_x, max_y)
    chao_y = max(16, max_y - 5)
    altura_arvore = calcular_altura_arvore(max_x, chao_y)
    linhas_arvore, enfeites = construir_arvore(altura_arvore)
    estrelas = criar_estrelas_fundo(max_y, max_x)
    montanhas = criar_montanhas(max_x, chao_y)
    floresta = criar_floresta(max_x, chao_y)
    banco_neve = criar_banco_neve(max_x)

    modo_random = True
    proximo_evento_random = random.randint(55, 130)

    aurora_ativa = True
    modo_luz_idx = 0
    modo_neve_idx = 1
    neve = [criar_floco(max_y, max_x, topo=False) for _ in range(MODOS_NEVE[modo_neve_idx][1])]

    treno = None
    proximo_treno = random.randint(45, 100)
    particulas_treno = []

    estrela_cadente = None

    # Chaminés + fumaça
    fumaca_casa_ativa = True
    fumaca_chale_ativa = True
    proxima_troca_fumaca = random.randint(80, 180)
    particulas_fumaca = []

    # Moradores vivos da vila
    moradores = []
    particulas_acao = []
    lamp_boost = {}
    proximo_morador = 25

    ultima_dim = (max_x, max_y)
    frame = 0
    mensagem = "✦  Feliz Natal!  ✦"
    chars_neve_chao = ["_", "▁", "▂", "▃"]

    sys.stdout.write("\033[?1049h\033[?25l\033[2J")
    sys.stdout.flush()

    try:
        with LeitorTeclado() as teclado:
            while True:
                max_x, max_y = shutil.get_terminal_size(fallback=(140, 40))
                if (max_x, max_y) != ultima_dim:
                    ultima_dim = (max_x, max_y)
                    tela = Tela(max_x, max_y)
                    chao_y = max(16, max_y - 5)
                    altura_arvore = calcular_altura_arvore(max_x, chao_y)
                    linhas_arvore, enfeites = construir_arvore(altura_arvore)
                    estrelas = criar_estrelas_fundo(max_y, max_x)
                    montanhas = criar_montanhas(max_x, chao_y)
                    floresta = criar_floresta(max_x, chao_y)
                    banco_neve = criar_banco_neve(max_x)
                    moradores = []
                    particulas_fumaca = []
                    particulas_acao = []
                    lamp_boost = {}
                    sys.stdout.write("\033[2J")

                chao_y = max(16, max_y - 5)
                largura_arvore = len(linhas_arvore[-1]) if linhas_arvore else 20
                layout = calcular_layout(max_x, largura_arvore)
                arvore_x = layout["arvore_x"]
                casa_x = layout["casa_x"]
                chale_x = layout["chale_x"]
                capela_x = layout["capela_x"]
                boneco_neve_x = layout["boneco_neve_x"]

                y_tronco = chao_y - 2
                inicio_y = y_tronco - 3 - altura_arvore
                y_casa = chao_y - CASA_ALTURA
                y_chale = chao_y - CHALE_ALTURA
                y_capela = chao_y - CAPELA_ALTURA

                tecla = teclado.ler()
                if tecla is not None:
                    if tecla in ("q", "Q", "\x1b", "\x03"):
                        break
                    elif tecla in ("r", "R"):
                        modo_random = not modo_random
                        if modo_random:
                            proximo_evento_random = frame + random.randint(35, 95)
                    elif tecla in ("m", "M", " "):
                        modo_luz_idx = (modo_luz_idx + 1) % len(MODOS_LUZ)
                    elif tecla in ("n", "N"):
                        modo_neve_idx = (modo_neve_idx + 1) % len(MODOS_NEVE)
                        ajustar_neve(neve, modo_neve_idx, max_y, max_x)
                    elif tecla in ("a", "A"):
                        aurora_ativa = not aurora_ativa
                    elif tecla in ("t", "T"):
                        if treno is None:
                            treno = [random.randint(1, max(2, min(5, inicio_y))), -len(TRENO_MID)]
                    elif tecla in ("c", "C"):
                        spawn_morador_aleatorio(moradores, layout, max_x, profissao_forcada="cafe")
                    elif tecla in ("v", "V"):
                        spawn_morador_aleatorio(moradores, layout, max_x)

                # Modo Random: altera situações em intervalos aleatórios
                if modo_random and frame >= proximo_evento_random:
                    proximo_evento_random = frame + random.randint(55, 155)
                    acoes = random.sample(
                        ["luz", "neve", "fumaca", "morador", "treno", "estrela", "aurora"],
                        k=random.randint(1, 2),
                    )
                    for acao in acoes:
                        if acao == "luz":
                            modo_luz_idx = random.randint(1, len(MODOS_LUZ) - 1)
                        elif acao == "neve":
                            modo_neve_idx = random.randint(0, len(MODOS_NEVE) - 1)
                            ajustar_neve(neve, modo_neve_idx, max_y, max_x)
                        elif acao == "fumaca":
                            fumaca_casa_ativa = random.random() < 0.7
                            fumaca_chale_ativa = random.random() < 0.7
                            proxima_troca_fumaca = frame + random.randint(90, 200)
                        elif acao == "morador":
                            spawn_morador_aleatorio(moradores, layout, max_x)
                        elif acao == "treno" and treno is None:
                            treno = [random.randint(1, max(2, min(5, inicio_y))), -len(TRENO_MID)]
                        elif acao == "estrela" and estrela_cadente is None and max_x > 25:
                            da_esq = random.random() < 0.5
                            ex_ini = random.randint(2, max_x // 3) if da_esq else random.randint(max_x * 2 // 3, max_x - 3)
                            estrela_cadente = [random.uniform(1, max(2, inicio_y + 2)), float(ex_ini), 0.45, 2.4 if da_esq else -2.4, 18]
                        elif acao == "aurora":
                            aurora_ativa = random.random() < 0.75

                if frame >= proxima_troca_fumaca:
                    fumaca_casa_ativa = random.random() < 0.65
                    fumaca_chale_ativa = random.random() < 0.65
                    proxima_troca_fumaca = frame + random.randint(90, 220)

                # Spawn natural de moradores mantendo a vila viva
                if layout["portas"] and frame >= proximo_morador:
                    spawn_morador_aleatorio(moradores, layout, max_x)
                    proximo_morador = frame + random.randint(45, 110)

                eventos_out = {}
                portas_abertas = atualizar_moradores(
                    moradores, layout, chao_y, frame, particulas_acao, banco_neve, lamp_boost, eventos_out
                )
                if eventos_out.get("abasteceu_chale"):
                    fumaca_chale_ativa = True
                    proxima_troca_fumaca = max(proxima_troca_fumaca, frame + 150)

                atualizar_particulas_acao(particulas_acao)

                tela.limpar()

                # 1. Estrelas no céu
                for ey, ex, efase, echar in estrelas:
                    if ey >= chao_y - 2:
                        continue
                    brilho = math.sin(frame * 0.16 + efase)
                    if brilho > 0.35:
                        tela.addstr(ey, ex, echar, 12, A_BOLD)
                    elif brilho > -0.35:
                        tela.addstr(ey, ex, echar, 13, A_DIM)

                # 2. Aurora Boreal + Lua crescente
                if aurora_ativa:
                    desenhar_aurora(tela, max_x, chao_y, frame)
                desenhar_lua(tela, max_x)

                # 3. Estrela cadente
                if estrela_cadente is None and random.random() < 0.012 and max_x > 25:
                    da_esq = random.random() < 0.5
                    ex_ini = random.randint(2, max_x // 3) if da_esq else random.randint(max_x * 2 // 3, max_x - 3)
                    estrela_cadente = [random.uniform(1, max(2, inicio_y + 2)), float(ex_ini), 0.45, 2.4 if da_esq else -2.4, 18]

                if estrela_cadente is not None:
                    ey, ex, edy, edx, vida = estrela_cadente
                    sentido = -1 if edx > 0 else 1
                    tela.addstr(int(ey), int(ex), "✦", 12, A_BOLD)
                    tela.addstr(int(ey - edy), int(ex + sentido * 2), "·", 5, A_BOLD)
                    tela.addstr(int(ey - edy * 2), int(ex + sentido * 4), ".", 13, A_DIM)
                    ey += edy
                    ex += edx
                    vida -= 1
                    if vida <= 0 or ex < -5 or ex > max_x + 5 or ey > chao_y - 3:
                        estrela_cadente = None
                    else:
                        estrela_cadente = [ey, ex, edy, edx, vida]

                # 4. Trenó do Papai Noel + rastro mágico
                if treno is None and frame >= proximo_treno:
                    treno = [random.randint(1, max(2, min(5, inicio_y))), -len(TRENO_MID)]

                if treno is not None:
                    ty, tx = treno
                    ix = int(tx)
                    desenhar_treno(tela, ty, ix, frame)
                    if frame % 2 == 0:
                        particulas_treno.append([
                            ty + random.choice([0, 1, 2]),
                            ix - 1,
                            random.randint(8, 15),
                            random.choice(["✦", "*", "·", "."]),
                        ])
                    tx += 1.05
                    if tx > max_x + 3:
                        treno = None
                        proximo_treno = frame + random.randint(220, 360)
                    else:
                        treno = [ty, tx]

                novas_particulas = []
                for py, px, vida, pch in particulas_treno:
                    cor_p = 5 if vida > 8 else (4 if vida > 4 else 13)
                    tela.addstr(py, px, pch, cor_p, A_BOLD if vida > 6 else A_DIM)
                    if vida > 1:
                        novas_particulas.append([py, px, vida - 1, pch])
                particulas_treno = novas_particulas

                # 5. Montanhas nevadas e floresta de pinheiros ao fundo
                desenhar_montanhas(tela, montanhas, chao_y)
                desenhar_floresta(tela, floresta, chao_y)

                # 6. Fumaça das chaminés
                vento = math.sin(frame * 0.04) * 0.24
                if casa_x is not None and fumaca_casa_ativa and frame % 4 == 0:
                    max_v = random.randint(20, 30)
                    particulas_fumaca.append([
                        float(y_casa - 1),
                        float(casa_x + CHAMINE_DX + random.uniform(-0.3, 0.3)),
                        max_v, max_v, random.uniform(0, math.tau),
                    ])
                if chale_x is not None and fumaca_chale_ativa and frame % 5 == 0:
                    max_v = random.randint(18, 28)
                    particulas_fumaca.append([
                        float(y_chale - 1),
                        float(chale_x + CHALE_CHAMINE_DX + random.uniform(-0.3, 0.3)),
                        max_v, max_v, random.uniform(0, math.tau),
                    ])

                nova_fumaca = []
                for fy, fx, vida, max_v, fase_f in particulas_fumaca:
                    fy -= 0.26
                    fx += vento * 0.9 + math.sin(frame * 0.18 + fase_f) * 0.16 + 0.05
                    vida -= 1
                    if vida > 0 and fy >= 0:
                        nova_fumaca.append([fy, fx, vida, max_v, fase_f])
                particulas_fumaca = nova_fumaca
                desenhar_fumaca(tela, particulas_fumaca)

                # 7. Vilinha natalina (Pilha de lenha + Capela + Chalé + Casinha + Lampiões)
                if layout["portas"]:
                    desenhar_pilha_lenha(tela, layout["lenha_x"], chao_y)
                if capela_x is not None:
                    desenhar_capela(tela, y_capela, capela_x, frame, portas_abertas["capela"])
                if chale_x is not None:
                    desenhar_chale(tela, y_chale, chale_x, frame, portas_abertas["chale"], fumaca_chale_ativa)
                if casa_x is not None:
                    desenhar_casinha(tela, y_casa, casa_x, frame, portas_abertas["casa"], fumaca_casa_ativa)
                for lx in layout["lampioes"]:
                    desenhar_lampiao(tela, lx, chao_y, frame, brilho_extra=lamp_boost.get(lx, 0) > frame)

                # 8. Árvore gigante
                fase_estrela = (frame // 4) % 4
                if fase_estrela == 0:
                    r0, r1 = "  |  ", "- ★ -"
                elif fase_estrela == 1:
                    r0, r1 = "\\ | /", "  ✦  "
                elif fase_estrela == 2:
                    r0, r1 = ". ✧ .", "~ ★ ~"
                else:
                    r0, r1 = "  |  ", "  ★  "

                tela.addstr(inicio_y, arvore_x - 2, r0, 4, A_DIM)
                tela.addstr(inicio_y + 1, arvore_x - 2, r1, 5, A_BOLD)
                tela.addstr(inicio_y + 2, arvore_x - 1, "★★★", 4, A_BOLD)

                for r, linha in enumerate(linhas_arvore):
                    x_linha = arvore_x - len(linha) // 2
                    y_linha = inicio_y + 3 + r
                    for c, ch in enumerate(linha):
                        if c == 0 or c == len(linha) - 1:
                            cor = 3 if (r + frame // 6) % 2 == 0 else 2
                            attr = A_BOLD
                        elif ch == "_":
                            cor, attr = 1, A_NORMAL
                        else:
                            cor = 2 if (r + c) % 2 == 0 else 1
                            attr = A_NORMAL
                        tela.addstr(y_linha, x_linha + c, ch, cor, attr)

                if MODOS_LUZ[modo_luz_idx] == "Auto":
                    reais = MODOS_LUZ[1:]
                    modo_ativo = reais[(frame // 95) % len(reais)]
                else:
                    modo_ativo = MODOS_LUZ[modo_luz_idx]

                for enfeite in enfeites:
                    cor, atrib = cor_do_enfeite(enfeite, modo_ativo, frame)
                    r = enfeite["r"]
                    x_linha = arvore_x - len(linhas_arvore[r]) // 2
                    tela.addstr(inicio_y + 3 + r, x_linha + enfeite["c"], enfeite["char"], cor, atrib)

                tela.addstr(y_tronco, arvore_x - 2, "|  |", 14, A_BOLD)
                tela.addstr(y_tronco + 1, arvore_x - 3, "[____]", 14, A_NORMAL)
                if max_x >= 38:
                    desenhar_presentes(tela, y_tronco, arvore_x, largura_arvore)

                # 9. Boneco de neve + Moradores + Partículas das tarefas
                if boneco_neve_x is not None:
                    desenhar_boneco_neve(tela, boneco_neve_x, chao_y, frame)
                for m in moradores:
                    desenhar_morador(tela, m, chao_y, frame)
                desenhar_particulas_acao(tela, particulas_acao)

                # 10. Neve caindo por cima da cena
                for floco in neve:
                    fy, fx, vel_y, fase_v, fchar, camada = floco
                    fy += vel_y
                    fx += vento * (0.4 + camada * 0.45) + math.sin(frame * 0.1 + fase_v) * 0.12

                    if fy >= chao_y:
                        ix_chao = int(fx) % max(1, max_x)
                        if ix_chao < len(banco_neve) and random.random() < 0.04:
                            if banco_neve[ix_chao] < len(chars_neve_chao) - 1:
                                banco_neve[ix_chao] += 1
                            elif random.random() < 0.35:
                                banco_neve[ix_chao] = 1
                        floco[:] = criar_floco(max_y, max_x, topo=True)
                        continue

                    fx %= max(1, max_x)
                    floco[0], floco[1] = fy, fx
                    if camada == 0:
                        cor_f, attr_f = 13, A_DIM
                    elif camada == 1:
                        cor_f, attr_f = 13, A_NORMAL
                    else:
                        cor_f, attr_f = 12, A_BOLD
                    tela.addstr(int(fy), int(fx), fchar, cor_f, attr_f)

                # 11. Chão de neve acumulado
                linha_neve = "".join(chars_neve_chao[n] for n in banco_neve[:max_x])
                tela.addstr(chao_y, 0, linha_neve, 12, A_NORMAL)

                # 12. Mensagem festiva com onda de cores
                y_msg = chao_y + 2
                centro_tela = max_x // 2
                x_msg = centro_tela - len(mensagem) // 2
                if y_msg < max_y - 1:
                    for i, ch in enumerate(mensagem):
                        if ch == " ":
                            continue
                        cor_m = CORES_QUENTES[(i + frame // 3) % len(CORES_QUENTES)]
                        tela.addstr(y_msg, x_msg + i, ch, cor_m, A_BOLD)

                # 13. Barra de atalhos
                hud = (
                    f"[r] random: {'ON' if modo_random else 'OFF'}  "
                    f"[m] luz: {MODOS_LUZ[modo_luz_idx]}  "
                    f"[n] neve: {MODOS_NEVE[modo_neve_idx][0]}  "
                    f"[a] aurora: {'ON' if aurora_ativa else 'OFF'}  "
                    f"[v] morador  [c] café  [t] trenó  [q] sair"
                )
                tela.addstr(max_y - 1, max(0, centro_tela - len(hud) // 2), hud, 15, A_DIM)

                tela.renderizar()
                frame += 1
                time.sleep(0.08)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[0m\033[?25h\033[?1049l")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
    print("Feliz Natal!")