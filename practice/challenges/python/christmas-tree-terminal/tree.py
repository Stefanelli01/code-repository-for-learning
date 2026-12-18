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
}

# Trenó + 2 renas (27 colunas fixas por linha)
TRENO_TOP = "   _            Y        Y "
TRENO_MID = " _/o\\__====___/|>===___/|>●"
TRENO_BOT_A = "`------'   /\\ /\\    /\\ /\\  "
TRENO_BOT_B = "`------'   // \\\\    // \\\\  "

MODOS_LUZ = ["Auto", "Onda Espiral", "Arco-íris", "Pisca Clássico", "Natal Quente"]
MODOS_NEVE = [("Leve", 35), ("Normal", 75), ("Nevasca", 140)]

CORES_ARCO_IRIS = [7, 6, 5, 3, 9, 10, 11, 8]
CORES_QUENTES = [7, 6, 4, 5, 12]


def habilitar_ansi_windows():
    if os.name != "nt":
        return
    try:
        import ctypes
        from ctypes import wintypes

        kernel32 = ctypes.windll.kernel32
        kernel32.GetStdHandle.argtypes = [wintypes.DWORD]
        kernel32.GetStdHandle.restype = wintypes.HANDLE
        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        mode = wintypes.DWORD()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        os.system("")


def estilo_ansi(cor_id, attr):
    fg = PALETA[cor_id]
    if attr == A_BOLD:
        return f"\033[0;1;38;5;{fg}m"
    if attr == A_DIM:
        return f"\033[0;2;38;5;{fg}m"
    return f"\033[0;38;5;{fg}m"


class Tela:
    def __init__(self, width, height):
        self.w = max(1, width)
        self.h = max(1, height)
        self.chars = [[" "] * self.w for _ in range(self.h)]
        self.styles = [[None] * self.w for _ in range(self.h)]

    def limpar(self):
        for y in range(self.h):
            self.chars[y] = [" "] * self.w
            self.styles[y] = [None] * self.w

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
            limite -= 1  # Evita rolagem no canto inferior direito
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
        ultimo_estilo = None
        for y in range(self.h):
            partes.append(f"\033[{y + 1};1H")
            row_c = self.chars[y]
            row_s = self.styles[y]
            limite = self.w - 1 if y == self.h - 1 else self.w
            for x in range(limite):
                estilo = row_s[x]
                if estilo != ultimo_estilo:
                    if estilo is None:
                        partes.append("\033[0m")
                    else:
                        partes.append(estilo_ansi(estilo[0], estilo[1]))
                    ultimo_estilo = estilo
                partes.append(row_c[x])
        if ultimo_estilo is not None:
            partes.append("\033[0m")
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
                        msvcrt.getwch()  # Ignora teclas especiais (setas, F1-F12)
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
                if linha[c] != "_" and random.random() < 0.30:
                    enfeites.append({
                        "r": r,
                        "c": c,
                        "char": random.choice(simbolos),
                        "fase": random.uniform(0, math.tau),
                        "cor_idx": random.randint(0, len(CORES_ARCO_IRIS) - 1),
                    })
    return linhas, enfeites


def criar_floco(max_y, max_x, topo=False):
    camada = random.choices([0, 1, 2], weights=[0.48, 0.34, 0.18])[0]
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


def criar_estrelas_fundo(max_y, max_x, qtd=28):
    estrelas = []
    limite_y = max(0, min(max_y - 1, int(max_y * 0.65)))
    for _ in range(qtd):
        estrelas.append((
            random.randint(0, limite_y),
            random.randint(0, max(0, max_x - 1)),
            random.uniform(0, math.tau),
            random.choice([".", "·", "✧"]),
        ))
    return estrelas


def criar_banco_neve(max_x):
    return [1 if random.random() < 0.75 else 2 for _ in range(max_x)]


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

    # Pisca Clássico
    pulso = math.sin(frame * 0.38 + fase * 2.0)
    cor = CORES_ARCO_IRIS[enfeite["cor_idx"]]
    if pulso > 0.65:
        return 12, A_BOLD
    if pulso > -0.1:
        return cor, A_BOLD
    return cor, A_DIM


def desenhar_presentes(tela, y_topo, centro_x):
    presentes = [
        (-17, " __x__ ", "[==|==]", 9, 12),
        (-9,  " _v_ ",   "[=|=]",   7, 5),
        (4,   " _v_ ",   "[=|=]",   8, 12),
        (10,  " __x__ ", "[==|==]", 10, 4),
    ]
    for dx, laco, caixa, cor_caixa, cor_fita in presentes:
        x_base = centro_x + dx
        for dy, linha in enumerate((laco, caixa)):
            for i, ch in enumerate(linha):
                if ch == " ":
                    continue
                cor = cor_fita if ch in ("v", "x", "|") else cor_caixa
                tela.addstr(y_topo + dy, x_base + i, ch, cor, A_BOLD)


def calcular_altura(max_x, max_y):
    por_altura = max(4, min(17, max_y - 12))
    por_largura = max(4, (max_x - 4) // 2)
    return min(por_altura, por_largura)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    habilitar_ansi_windows()

    max_x, max_y = shutil.get_terminal_size(fallback=(80, 24))
    tela = Tela(max_x, max_y)
    altura_arvore = calcular_altura(max_x, max_y)
    linhas_arvore, enfeites = construir_arvore(altura_arvore)
    estrelas = criar_estrelas_fundo(max_y, max_x)
    banco_neve = criar_banco_neve(max_x)

    modo_luz_idx = 0
    modo_neve_idx = 1
    neve = [criar_floco(max_y, max_x, topo=False) for _ in range(MODOS_NEVE[modo_neve_idx][1])]

    treno = None
    proximo_treno = 45
    particulas_treno = []

    estrela_cadente = None
    ultima_dim = (max_x, max_y)
    frame = 0
    mensagem = "✦  Feliz Natal!  ✦"
    chars_neve_chao = ["_", "▁", "▂", "▃"]

    # Entra na tela alternativa e esconde o cursor
    sys.stdout.write("\033[?1049h\033[?25l\033[2J")
    sys.stdout.flush()

    try:
        with LeitorTeclado() as teclado:
            while True:
                tecla = teclado.ler()
                if tecla is not None:
                    if tecla in ("q", "Q", "\x1b", "\x03"):
                        break
                    elif tecla in ("m", "M", " "):
                        modo_luz_idx = (modo_luz_idx + 1) % len(MODOS_LUZ)
                    elif tecla in ("n", "N"):
                        modo_neve_idx = (modo_neve_idx + 1) % len(MODOS_NEVE)
                        alvo = MODOS_NEVE[modo_neve_idx][1]
                        while len(neve) < alvo:
                            neve.append(criar_floco(max_y, max_x, topo=True))
                        if len(neve) > alvo:
                            neve = neve[:alvo]
                    elif tecla in ("t", "T"):
                        if treno is None:
                            treno = [1, -len(TRENO_MID)]

                max_x, max_y = shutil.get_terminal_size(fallback=(80, 24))
                if (max_x, max_y) != ultima_dim:
                    ultima_dim = (max_x, max_y)
                    tela = Tela(max_x, max_y)
                    altura_arvore = calcular_altura(max_x, max_y)
                    linhas_arvore, enfeites = construir_arvore(altura_arvore)
                    estrelas = criar_estrelas_fundo(max_y, max_x)
                    banco_neve = criar_banco_neve(max_x)
                    sys.stdout.write("\033[2J")

                altura_cena = altura_arvore + 7
                inicio_y = max(2, (max_y - altura_cena - 2) // 2)
                centro_x = max_x // 2
                chao_y = inicio_y + 5 + altura_arvore

                tela.limpar()

                # 1. Estrelas piscando no céu
                for ey, ex, efase, echar in estrelas:
                    if inicio_y + 2 <= ey <= chao_y - 1:
                        dist = abs(ex - centro_x)
                        r_rel = ey - (inicio_y + 3)
                        if dist <= max(2, r_rel + 2):
                            continue
                    brilho = math.sin(frame * 0.16 + efase)
                    if brilho > 0.35:
                        cor_e, attr_e = 12, A_BOLD
                    elif brilho > -0.35:
                        cor_e, attr_e = 13, A_DIM
                    else:
                        continue
                    tela.addstr(ey, ex, echar, cor_e, attr_e)

                # 2. Estrela cadente esporádica
                if estrela_cadente is None and random.random() < 0.012 and max_x > 25:
                    da_esquerda = random.random() < 0.5
                    ex_ini = (
                        random.randint(2, max_x // 3)
                        if da_esquerda
                        else random.randint(max_x * 2 // 3, max_x - 3)
                    )
                    edx = 2.2 if da_esquerda else -2.2
                    estrela_cadente = [random.uniform(0, max(1, inicio_y + 2)), float(ex_ini), 0.45, edx, 14]

                if estrela_cadente is not None:
                    ey, ex, edy, edx, vida = estrela_cadente
                    sentido = -1 if edx > 0 else 1
                    tela.addstr(int(ey), int(ex), "✦", 12, A_BOLD)
                    tela.addstr(int(ey - edy), int(ex + sentido * 2), "·", 5, A_BOLD)
                    tela.addstr(int(ey - edy * 2), int(ex + sentido * 4), ".", 13, A_DIM)
                    ey += edy
                    ex += edx
                    vida -= 1
                    if vida <= 0 or ex < -5 or ex > max_x + 5 or ey > chao_y - 2:
                        estrela_cadente = None
                    else:
                        estrela_cadente = [ey, ex, edy, edx, vida]

                # 3. Trenó do Papai Noel + rastro mágico
                if treno is None and frame >= proximo_treno:
                    y_treno = random.randint(0, max(0, min(2, inicio_y - 2)))
                    treno = [y_treno, -len(TRENO_MID)]

                if treno is not None:
                    ty, tx = treno
                    ix = int(tx)
                    desenhar_treno(tela, ty, ix, frame)
                    if frame % 2 == 0:
                        particulas_treno.append([
                            ty + random.choice([0, 1, 2]),
                            ix - 1,
                            random.randint(7, 13),
                            random.choice(["✦", "*", "·", "."]),
                        ])
                    tx += 0.9
                    if tx > max_x + 3:
                        treno = None
                        proximo_treno = frame + random.randint(200, 320)
                    else:
                        treno = [ty, tx]

                novas_particulas = []
                for py, px, vida, pch in particulas_treno:
                    cor_p = 5 if vida > 7 else (4 if vida > 3 else 13)
                    atrib_p = A_BOLD if vida > 6 else A_DIM
                    tela.addstr(py, px, pch, cor_p, atrib_p)
                    if vida > 1:
                        novas_particulas.append([py, px, vida - 1, pch])
                particulas_treno = novas_particulas

                # 4. Neve caindo com vento e parallax
                vento = math.sin(frame * 0.04) * 0.22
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

                # 5. Estrela do topo com halo pulsante
                fase_estrela = (frame // 4) % 4
                if fase_estrela == 0:
                    r0, r1 = "  |  ", "- ★ -"
                elif fase_estrela == 1:
                    r0, r1 = "\\ | /", "  ✦  "
                elif fase_estrela == 2:
                    r0, r1 = ". ✧ .", "~ ★ ~"
                else:
                    r0, r1 = "  |  ", "  ★  "

                tela.addstr(inicio_y, centro_x - 2, r0, 4, A_DIM)
                tela.addstr(inicio_y + 1, centro_x - 2, r1, 5, A_BOLD)
                tela.addstr(inicio_y + 2, centro_x - 1, "★★★", 4, A_BOLD)

                # 6. Corpo da árvore com sombreado verde
                for r, linha in enumerate(linhas_arvore):
                    x_linha = centro_x - len(linha) // 2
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

                # 7. Enfeites animados
                if MODOS_LUZ[modo_luz_idx] == "Auto":
                    reais = MODOS_LUZ[1:]
                    modo_ativo = reais[(frame // 95) % len(reais)]
                else:
                    modo_ativo = MODOS_LUZ[modo_luz_idx]

                for enfeite in enfeites:
                    cor, atrib = cor_do_enfeite(enfeite, modo_ativo, frame)
                    r = enfeite["r"]
                    x_linha = centro_x - len(linhas_arvore[r]) // 2
                    tela.addstr(inicio_y + 3 + r, x_linha + enfeite["c"], enfeite["char"], cor, atrib)

                # 8. Tronco e presentes
                y_tronco = inicio_y + 3 + altura_arvore
                tela.addstr(y_tronco, centro_x - 2, "|  |", 14, A_BOLD)
                tela.addstr(y_tronco + 1, centro_x - 3, "[____]", 14, A_NORMAL)
                if max_x >= 38:
                    desenhar_presentes(tela, y_tronco, centro_x)

                # 9. Chão de neve acumulado
                linha_neve = "".join(chars_neve_chao[n] for n in banco_neve[:max_x])
                tela.addstr(chao_y, 0, linha_neve, 12, A_NORMAL)

                # 10. Mensagem festiva com onda de cores
                y_msg = chao_y + 2
                x_msg = centro_x - len(mensagem) // 2
                if y_msg < max_y - 1:
                    for i, ch in enumerate(mensagem):
                        if ch == " ":
                            continue
                        cor_m = CORES_QUENTES[(i + frame // 3) % len(CORES_QUENTES)]
                        tela.addstr(y_msg, x_msg + i, ch, cor_m, A_BOLD)

                # 11. Barra discreta de atalhos
                hud = f"[m] luz: {MODOS_LUZ[modo_luz_idx]}   [n] neve: {MODOS_NEVE[modo_neve_idx][0]}   [t] trenó   [q] sair"
                tela.addstr(max_y - 1, max(0, centro_x - len(hud) // 2), hud, 15, A_DIM)

                tela.renderizar()
                frame += 1
                time.sleep(0.08)
    except KeyboardInterrupt:
        pass
    finally:
        # Restaura cores, cursor e tela normal do terminal
        sys.stdout.write("\033[0m\033[?25h\033[?1049l")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
    print("Feliz Natal!")