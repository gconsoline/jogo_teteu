"""
Pênaltis — Matheus (Palmeiras) vs Arthur (São Paulo)
Pixel Art Pygame — arquivo único, sem dependências externas
Controle: mouse para apontar, clique esquerdo para chutar
Meta: 100 gols
"""
import pygame
import sys
import math
import random

# ───────────────────────────── CONFIGURAÇÕES ────────────────────────────────
W, H   = 900, 600
FPS    = 60
META   = 100
pygame.init()
tela   = pygame.display.set_mode((W, H))
pygame.display.set_caption("Pênaltis — Matheus (PAL) × Arthur (SPF)")
clock  = pygame.time.Clock()
pygame.mouse.set_visible(False)

fG = pygame.font.SysFont("Courier New", 54, bold=True)
fM = pygame.font.SysFont("Courier New", 28, bold=True)
fP = pygame.font.SysFont("Courier New", 16)

# ──────────────────────────────── CORES ─────────────────────────────────────
CEU_T  = (80,  155, 245)
CEU_B  = (145, 205, 255)
GRAMA  = (42,  158, 42)
GRAMA2 = (35,  140, 35)
LINHA  = (225, 225, 225)
TRAVE  = (220, 180, 45)
REDE   = (185, 185, 185)
BRANCO = (255, 255, 255)
PRETO  = (0,   0,   0)
AMAR   = (255, 215, 0)
VERDE  = (10,  215, 10)
VERM   = (220, 40,  40)
CINZA  = (90,  90,  90)
PELE   = (210, 170, 120)
CABELO = (35,  22,  8)
CHUT   = (20,  20,  20)
LUVA   = (255, 195, 50)
SOMBRA = (0, 100, 0)

# ──────────────────────────── LAYOUT DO CAMPO ───────────────────────────────
HORIZONTE = H // 2   # linha do horizonte para perspectiva

GOL_L  = W // 2 - 165
GOL_R  = W // 2 + 165
GOL_H  = 92
GOL_B  = HORIZONTE        # base do gol na linha do gramado
GOL_T  = GOL_B - GOL_H   # topo sobe para cima

CHT_X  = W // 2
CHT_Y  = H - 85
BOLA_Y = CHT_Y - 22

GOL_CX = W // 2
GOL_CY = HORIZONTE   # goleiro posicionado na linha do gramado

# ─────────────────────────────── SOM (desativado) ───────────────────────────
SOM_GOL = SOM_APITO = SOM_DEFESA = SOM_TRAVE = SOM_FORA = None

def tocar(som): pass

# ──────────────────────────── UTILIDADES ────────────────────────────────────
def px(surf, cor, x, y, w, h):
    pygame.draw.rect(surf, cor, (int(x), int(y), int(w), int(h)))

def circ(surf, cor, cx, cy, r, larg=0):
    if int(r) < 1: return
    pygame.draw.circle(surf, cor, (int(cx), int(cy)), int(r), larg)

def _clamp(v, lo, hi): return max(lo, min(hi, v))

# ──────────────────────────── CENÁRIO ───────────────────────────────────────

# Nuvens pré-geradas (fixas)
_NUVENS = [(random.randint(50,840), random.randint(18,90), random.randint(28,55))
           for _ in range(7)]

def _nuvem(surf, x, y, r):
    pygame.draw.ellipse(surf, BRANCO, (x, y, r*2, r))
    pygame.draw.ellipse(surf, BRANCO, (x+r//2, y-r//3, int(r*1.2), r))
    pygame.draw.ellipse(surf, (230,240,255), (x, y+r//2, r*2, r//2))

def desenhar_cenario(surf):
    # céu gradiente
    for y in range(HORIZONTE):
        t = y / HORIZONTE
        r = int(CEU_T[0] + (CEU_B[0]-CEU_T[0])*t)
        g = int(CEU_T[1] + (CEU_B[1]-CEU_T[1])*t)
        b = int(CEU_T[2] + (CEU_B[2]-CEU_T[2])*t)
        pygame.draw.line(surf, (r,g,b), (0,y), (W,y))

    # nuvens
    for nx, ny, nr in _NUVENS:
        _nuvem(surf, nx, ny, nr)

    # sol
    circ(surf, (255,235,55), 820, 65, 38)
    circ(surf, (255,250,110),820, 65, 28)
    for a in range(0, 360, 40):
        rad = math.radians(a)
        x1 = 820+int(math.cos(rad)*42); y1 = 65+int(math.sin(rad)*42)
        x2 = 820+int(math.cos(rad)*56); y2 = 65+int(math.sin(rad)*56)
        pygame.draw.line(surf,(255,220,40),(x1,y1),(x2,y2),3)

    # gramado com perspectiva (listras convergem para o horizonte)
    pygame.draw.rect(surf, GRAMA, (0, HORIZONTE, W, H-HORIZONTE))
    # listras de perspectiva
    vp_x = W // 2   # ponto de fuga
    vp_y = HORIZONTE
    for i, col in enumerate([GRAMA, GRAMA2] * 10):
        ang = -40 + i * 8
        rad = math.radians(ang)
        ex  = vp_x + int(math.cos(rad) * W * 2)
        ey  = H + int(math.sin(rad) * H)
        pygame.draw.line(surf, col, (vp_x, vp_y), (ex, ey), 2)

    # linhas do campo
    pygame.draw.line(surf, LINHA, (0, HORIZONTE), (W, HORIZONTE), 2)
    # grande área em perspectiva
    pygame.draw.line(surf, LINHA, (GOL_L-30, GOL_B+2), (GOL_L-70, H-30), 2)
    pygame.draw.line(surf, LINHA, (GOL_R+30, GOL_B+2), (GOL_R+70, H-30), 2)
    pygame.draw.line(surf, LINHA, (GOL_L-70, H-30), (GOL_R+70, H-30), 2)
    # pequena área
    pygame.draw.line(surf, LINHA, (GOL_L+10, GOL_B+2), (GOL_L-10, H-80), 2)
    pygame.draw.line(surf, LINHA, (GOL_R-10, GOL_B+2), (GOL_R+10, H-80), 2)
    pygame.draw.line(surf, LINHA, (GOL_L-10, H-80), (GOL_R+10, H-80), 2)
    # marca do pênalti
    circ(surf, LINHA, CHT_X, BOLA_Y+22, 5)
    # círculo central
    circ(surf, LINHA, W//2, H-55, 55, 2)

    # arquibancadas com perspectiva
    # esquerda
    pygame.draw.polygon(surf, (55,48,42), [(0,HORIZONTE-55),(260,HORIZONTE-55),(260,HORIZONTE),(0,HORIZONTE)])
    pygame.draw.polygon(surf, (45,38,32), [(0,HORIZONTE-80),(260,HORIZONTE-80),(260,HORIZONTE-55),(0,HORIZONTE-55)])
    # direita
    pygame.draw.polygon(surf, (55,48,42), [(W-260,HORIZONTE-55),(W,HORIZONTE-55),(W,HORIZONTE),(W-260,HORIZONTE)])
    pygame.draw.polygon(surf, (45,38,32), [(W-260,HORIZONTE-80),(W,HORIZONTE-80),(W,HORIZONTE-55),(W-260,HORIZONTE-55)])
    # colunas
    for i in range(0, 260, 22):
        pygame.draw.line(surf,(35,30,24),(i,HORIZONTE-80),(i,HORIZONTE),1)
        pygame.draw.line(surf,(35,30,24),(W-260+i,HORIZONTE-80),(W-260+i,HORIZONTE),1)


def desenhar_gol(surf):
    # rede com perspectiva (linhas convergem levemente)
    mid = (GOL_L + GOL_R) // 2
    for i in range(0, GOL_R-GOL_L, 12):
        bx2 = GOL_L + i
        # convergência sutil para o centro
        tx = mid + (bx2 - mid) * 0.85
        pygame.draw.line(surf, REDE, (int(tx), GOL_T), (bx2, GOL_B), 1)
    for j in range(0, GOL_H+2, 10):
        shrink = j / GOL_H * 0.08
        pygame.draw.line(surf, REDE,
                         (int(GOL_L + (GOL_R-GOL_L)*shrink), GOL_T+j),
                         (int(GOL_R - (GOL_R-GOL_L)*shrink), GOL_T+j), 1)

    # sombra gol no gramado
    pygame.draw.ellipse(surf, (20,100,20),
                        (GOL_L+10, GOL_B-4, GOL_R-GOL_L-20, 10))

    # traves com brilho
    pygame.draw.rect(surf, (120,90,15),(GOL_L-9,  GOL_T-11, 11, GOL_H+13))  # sombra L
    pygame.draw.rect(surf, (120,90,15),(GOL_R+2,  GOL_T-11, 11, GOL_H+13))  # sombra R
    pygame.draw.rect(surf, TRAVE,      (GOL_L-7,  GOL_T-10, 10, GOL_H+12))
    pygame.draw.rect(surf, TRAVE,      (GOL_R-3,  GOL_T-10, 10, GOL_H+12))
    pygame.draw.rect(surf, TRAVE,      (GOL_L-7,  GOL_T-16, GOL_R-GOL_L+18, 10))
    # brilho trave (linha clara)
    pygame.draw.rect(surf, (255,235,100),(GOL_L-5,GOL_T-10, 3, GOL_H+10))
    pygame.draw.rect(surf, (255,235,100),(GOL_R+1,GOL_T-10, 3, GOL_H+10))
    # linha do gol
    pygame.draw.rect(surf, LINHA, (GOL_L-6, GOL_B, GOL_R-GOL_L+14, 3))


# ──────────────────────────── JOGADORES ─────────────────────────────────────

def desenhar_jogador(surf, cx, by, palm: bool, goleiro=False,
                     comem=False, frame=0, chutando=False, chute_frame=0):
    ox = cx
    cs = (10, 128, 10)  if palm else (200, 20, 20)    # camisa: verde PAL / vermelha SPF
    cc = (235,235,235)  if palm else (235,235,235)     # calção: branco ambos
    mc = (10, 120, 10)  if palm else (20, 20, 20)      # meias: verde PAL / preta SPF
    ls = (235,235,235)  if palm else (240,240,240)     # listra camisa: branca ambos

    # sombra no chão
    pygame.draw.ellipse(surf, (20,100,20), (ox-16, by-4, 32, 8))

    # chuteiras
    px(surf, CHUT, ox-13, by-8,  12, 8)
    if chutando and chute_frame < 8:
        # perna direita levantada no chute
        angle = chute_frame * 10
        lx = ox + int(math.sin(math.radians(angle)) * 14)
        ly = by - 8 - int(math.cos(math.radians(angle)) * 10)
        px(surf, CHUT, lx, ly, 10, 7)
    else:
        px(surf, CHUT, ox+1, by-8, 12, 8)

    # meias
    px(surf, mc, ox-12, by-16, 11, 8)
    px(surf, mc, ox+1,  by-16, 11, 8)
    # pernas
    px(surf, PELE, ox-12, by-26, 11, 10)
    if chutando and chute_frame < 8:
        angle2 = chute_frame * 12
        lx2 = ox + int(math.sin(math.radians(angle2)) * 12)
        ly2 = by - 26 - int(math.cos(math.radians(angle2)) * 8)
        px(surf, PELE, lx2, ly2, 10, 10)
    else:
        px(surf, PELE, ox+1, by-26, 11, 10)
    # calção
    px(surf, cc, ox-13, by-34, 26, 8)
    # camisa
    px(surf, cs, ox-13, by-55, 26, 21)
    px(surf, ls, ox-3,  by-55,  6, 21)
    # braços comemoração / padrão
    if comem and frame == 1:
        px(surf, cs,   ox-21, by-64, 8, 15)
        px(surf, cs,   ox+13, by-64, 8, 15)
        px(surf, PELE, ox-21, by-72, 7,  8)
        px(surf, PELE, ox+14, by-72, 7,  8)
    elif goleiro:
        # goleiro com braços semi-abertos (prontidão)
        px(surf, cs,   ox-22, by-50, 9, 12)
        px(surf, cs,   ox+13, by-50, 9, 12)
        px(surf, PELE, ox-22, by-40, 7,  8)
        px(surf, PELE, ox+14, by-40, 7,  8)
        circ(surf, LUVA, ox-20, by-42, 8)
        circ(surf, LUVA, ox+21, by-42, 8)
        # brilho da luva
        circ(surf, (255,235,120), ox-18, by-44, 3)
        circ(surf, (255,235,120), ox+19, by-44, 3)
    else:
        px(surf, cs,   ox-21, by-52, 8, 15)
        px(surf, cs,   ox+13, by-52, 8, 15)
        px(surf, PELE, ox-21, by-40, 7,  8)
        px(surf, PELE, ox+14, by-40, 7,  8)
    # pescoço
    px(surf, PELE, ox-4, by-59, 8, 5)
    # cabeça
    px(surf, PELE,   ox-9, by-75, 18, 17)
    px(surf, CABELO, ox-9, by-75, 18,  5)
    # olhos
    px(surf, (30,30,30), ox-6, by-66, 3, 3)
    px(surf, (30,30,30), ox+3, by-66, 3, 3)
    # boca (sorri na comemoração)
    if comem:
        pygame.draw.arc(surf, (155,75,55), (ox-4, by-62, 8, 5), 3.14, 0, 2)
    else:
        px(surf, (155,75,55), ox-3, by-60, 6, 2)


# ──────────────────────────── BOLA ──────────────────────────────────────────

def desenhar_bola(surf, bx, by, raio, spin=0.0):
    cx, cy = int(bx), int(by)
    r = max(5, int(raio))

    # sombra no gramado (elipse projetada, só quando bola está no ar)
    sombra_y = max(HORIZONTE + 10, int(by + (H - by) * 0.4))
    sombra_r = max(4, int(r * (1 - (H - by) / H * 0.7)))
    pygame.draw.ellipse(surf, (20,100,20),
                        (cx-sombra_r, sombra_y-sombra_r//3,
                         sombra_r*2, sombra_r//2))

    # corpo
    circ(surf, (245,245,245), cx, cy, r)

    # painéis rotacionando com spin
    for i, a_base in enumerate(range(0, 360, 60)):
        a = a_base + spin * 180 / math.pi
        rad = math.radians(a)
        mx2 = cx + int(math.cos(rad) * r * 0.62)
        my2 = cy + int(math.sin(rad) * r * 0.62)
        circ(surf, (20,20,20), mx2, my2, max(2, r//4))

    # painel central
    circ(surf, (20,20,20), cx, cy, max(2, r//3))
    # borda
    circ(surf, (60,60,60), cx, cy, r, 2)
    # brilho especular
    circ(surf, BRANCO, cx - r//3, cy - r//3, max(2, r//5))
    circ(surf, (200,200,200), cx - r//5, cy - r//5, max(1, r//8))


# ────────────────────────────── TORCIDA ─────────────────────────────────────

class Torcedor:
    _PALM = [(10,120,10),(0,100,0),(20,80,20),(50,160,50)]
    _SPFC = [(200,20,20),(180,15,15),(20,20,20),(235,235,235)]  # vermelho, preto, branco
    _PELE = [(210,170,120),(190,145,100),(230,195,150),(165,120,85)]
    _CAB  = [(35,22,8),(80,55,20),(200,160,80),(10,10,10),(155,100,45)]

    def __init__(self, x, y, palm: bool):
        self.x  = x
        self.y  = y
        self.palm = palm
        pal = self._PALM if palm else self._SPFC
        self.cs   = random.choice(pal)
        self.cp   = random.choice(self._PELE)
        self.cc   = random.choice(self._CAB)
        self.fase = random.uniform(0, math.pi*2)
        self._on  = False
        self._t   = 0
        self._escala = random.uniform(0.85, 1.1)

    def comemorar(self): self._on = True; self._t = 0

    def atualizar(self):
        if self._on:
            self._t += 1
            if self._t > 130: self._on = False; self._t = 0

    def desenhar(self, surf):
        sc = self._escala
        dy = 0
        if self._on:
            dy = -int(abs(math.sin(self._t*0.18+self.fase))*14)
        cx, cy = self.x, self.y + dy
        s = int(7 * sc)

        # cadeira
        cc = (0,88,0) if self.palm else (140,10,10)
        px(surf, cc, cx-s, cy+s, s*2, int(s*1.4))
        # corpo
        px(surf, self.cs, cx-int(s*.9), cy-s, int(s*1.8), int(s*2.2))
        # cabeça
        circ(surf, self.cp, cx, cy-int(s*2.2), s)
        px(surf, self.cc, cx-s, cy-int(s*3.1), s*2, int(s*1.1))
        if self._on:
            px(surf, self.cs, cx-int(s*2.2), cy-int(s*2.5), int(s*.9), int(s*1.4))
            px(surf, self.cs, cx+int(s*1.1), cy-int(s*2.5), int(s*.9), int(s*1.4))
            circ(surf, self.cp, cx-int(s*1.9), cy-int(s*3.3), int(s*.7))
            circ(surf, self.cp, cx+int(s*2.0), cy-int(s*3.3), int(s*.7))
            if self.fase < math.pi:
                cb = (10,130,10) if self.palm else (200,20,20)
                px(surf, cb, cx+int(s*1.4), cy-int(s*4.6), int(s*1.6), int(s*1.3))
                pygame.draw.line(surf, (155,115,55),
                                 (cx+int(s*1.4), cy-int(s*4.6)),
                                 (cx+int(s*1.4), cy-int(s*2.7)), 2)


class Torcida:
    def __init__(self):
        self.todos: list[Torcedor] = []
        # Palmeiras — esquerda 4×11
        for f in range(4):
            for c in range(11):
                scale = 1.0 - f * 0.08
                x = int(14 + c * 22 * scale)
                y = int(HORIZONTE - 20 - f * 20)
                self.todos.append(Torcedor(x, y, True))
        # São Paulo — direita 4×11
        for f in range(4):
            for c in range(11):
                scale = 1.0 - f * 0.08
                x = int(W - 258 + c * 22 * scale)
                y = int(HORIZONTE - 20 - f * 20)
                self.todos.append(Torcedor(x, y, False))

    def _palm(self): return [t for t in self.todos if t.palm]
    def _spfc(self): return [t for t in self.todos if not t.palm]
    def gol_palm(self):
        for t in self._palm(): t.comemorar()
    def gol_cori(self):
        for t in self._spfc(): t.comemorar()
    def atualizar(self):
        for t in self.todos: t.atualizar()
    def desenhar(self, surf):
        for t in self.todos: t.desenhar(surf)


# ─────────────────────────── PARTÍCULAS DE GOL ──────────────────────────────

class Particulas:
    def __init__(self):
        self._ps: list[dict] = []

    def explodir(self, x, y, cor):
        for _ in range(40):
            angle = random.uniform(0, math.pi*2)
            speed = random.uniform(2, 9)
            self._ps.append({
                "x": float(x), "y": float(y),
                "vx": math.cos(angle)*speed,
                "vy": math.sin(angle)*speed - random.uniform(1,4),
                "cor": cor, "vida": random.randint(30, 70),
                "r": random.randint(2, 6),
            })

    def atualizar(self):
        vivos = []
        for p in self._ps:
            p["x"]  += p["vx"]
            p["y"]  += p["vy"]
            p["vy"] += 0.25   # gravidade
            p["vida"] -= 1
            if p["vida"] > 0:
                vivos.append(p)
        self._ps = vivos

    def desenhar(self, surf):
        for p in self._ps:
            alpha = _clamp(p["vida"] * 4, 0, 255)
            circ(surf, p["cor"], p["x"], p["y"], p["r"])

particulas = Particulas()


# ─────────────────────────────── ESTADOS ────────────────────────────────────
ST_AGUARDA   = 0
ST_VOO       = 1
ST_RESULTADO = 2
ST_FIM       = 3


def novo_estado():
    return {
        "gols_matheus": 0,
        "gols_arthur":  0,
        "chutador":     0,
        # bola
        "bx": float(CHT_X), "by": float(BOLA_Y),
        "vx": 0.0,          "vy": 0.0,
        "bola_ativa": False,
        "braio": 11.0,
        "spin":  0.0,        # rotação visual
        # goleiro — posição animada suavemente
        "g_x":    float(GOL_CX),
        "g_alvo": float(GOL_CX),
        "g_rand": random.randint(-50, 50),
        # estado
        "estado":  ST_AGUARDA,
        "timer":   0,
        "msg":     "",
        "msg_cor": BRANCO,
        "msg_t":   0,
        # animações
        "comem":    False, "comem_t":   0,
        "chutando": False, "chute_t":   0,
        "result":   "",
    }


g = novo_estado()
torcida = Torcida()


def nome_chutador(g): return "Matheus" if g["chutador"]==0 else "Arthur"
def eh_palm(g):       return g["chutador"] == 0

def resetar_bola(g):
    g["bx"] = float(CHT_X); g["by"] = float(BOLA_Y)
    g["vx"] = 0.0;           g["vy"] = 0.0
    g["bola_ativa"] = False
    g["braio"] = 11.0;       g["spin"] = 0.0

def configurar_turno(g):
    resetar_bola(g)
    g["g_x"]    = float(GOL_CX)
    g["g_alvo"] = float(GOL_CX)
    g["g_rand"] = random.randint(-50, 50)
    g["comem"]  = False; g["chutando"] = False
    g["estado"] = ST_AGUARDA
    g["timer"]  = 0; g["msg"] = ""; g["msg_t"] = 0

def chutar(g, mx, my):
    my = min(my, GOL_B + 35)
    dx = mx - g["bx"]; dy = my - g["by"]
    d  = math.hypot(dx, dy) or 1
    vel = 22
    g["vx"] = dx/d * vel
    g["vy"] = dy/d * vel
    # spin lateral proporcional ao desvio horizontal
    g["spin"] = (mx - W//2) / (W//2) * 2.0
    g["bola_ativa"] = True
    g["chutando"]   = True; g["chute_t"] = 0

    # goleiro decide lado com 28% de aleatoriedade
    if random.random() < 0.28:
        lado = random.choice([-1, 0, 1])
    elif mx < W//2 - 35:  lado = -1
    elif mx > W//2 + 35:  lado = 1
    else:                 lado = 0

    g["g_alvo"] = GOL_CX + g["g_rand"] + lado * 70
    g["estado"] = ST_VOO

def bola_no_gol(bx, by):
    return GOL_L <= bx <= GOL_R and GOL_T-14 <= by <= GOL_B

def checar_resultado(g):
    bx, by = g["bx"], g["by"]
    if by <= GOL_B:
        # colisão goleiro
        dist_g = math.hypot(bx - g["g_x"], by - GOL_CY)
        if dist_g < 42 and GOL_L <= bx <= GOL_R:
            return "defesa"
        if bola_no_gol(bx, by):
            return "gol"
        if by <= GOL_B + 6:
            # trave?
            if abs(bx - GOL_L) < 10 or abs(bx - GOL_R) < 10:
                return "trave"
            return "fora"
    if by < -20:              return "fora"
    if bx < 0 or bx > W:     return "fora"
    if abs(g["vx"]) < 0.3 and abs(g["vy"]) < 0.3 and g["bola_ativa"]:
        return "defesa"
    return None

def aplicar_resultado(g, res):
    g["bola_ativa"] = False
    g["result"]     = res
    g["estado"]     = ST_RESULTADO
    g["timer"]      = 0
    if res == "gol":
        if eh_palm(g):
            g["gols_matheus"] += 1; torcida.gol_palm()
            g["msg_cor"] = VERDE
            particulas.explodir(int(g["bx"]), int(g["by"]), (10,220,10))
            particulas.explodir(int(g["bx"]), int(g["by"]), BRANCO)
        else:
            g["gols_arthur"]  += 1; torcida.gol_cori()
            g["msg_cor"] = (220, 40, 40)
            particulas.explodir(int(g["bx"]), int(g["by"]), (220, 40, 40))
            particulas.explodir(int(g["bx"]), int(g["by"]), PRETO)
        g["msg"]    = f"⚽ GOL DE {nome_chutador(g).upper()}!"
        g["comem"]  = True; g["comem_t"] = 0
        tocar(SOM_GOL)
        if g["gols_matheus"] >= META or g["gols_arthur"] >= META:
            g["estado"] = ST_FIM
    elif res == "defesa":
        g["msg"] = "🧤 DEFENDIDO!"; g["msg_cor"] = VERM
        tocar(SOM_DEFESA)
    elif res == "trave":
        g["msg"] = "😱 NA TRAVE!"; g["msg_cor"] = AMAR
        tocar(SOM_TRAVE)
    elif res == "fora":
        g["msg"] = "❌ FORA!"; g["msg_cor"] = VERM
        tocar(SOM_FORA)


# ─────────────────────────────── UI ─────────────────────────────────────────

def desenhar_mira(surf, mx, my, bx, by):
    dx, dy = mx-bx, my-by
    d = math.hypot(dx, dy) or 1
    for i in range(1, int(d//12)):
        t = i*12/d
        ppx = int(bx+dx*t); ppy = int(by+dy*t)
        if i%2==0: circ(surf, AMAR, ppx, ppy, 2)
    # indicador de zona do gol
    if GOL_T <= my <= GOL_B and GOL_L <= mx <= GOL_R:
        circ(surf, (100,255,100), mx, my, 16, 2)
    circ(surf, AMAR, mx, my, 13, 2)
    pygame.draw.line(surf, AMAR, (mx-17,my),(mx+17,my),2)
    pygame.draw.line(surf, AMAR, (mx,my-17),(mx,my+17),2)


def desenhar_placar(surf, g):
    pygame.draw.rect(surf,(0,0,0,0),(W//2-148,5,296,100))
    pygame.draw.rect(surf,(0,0,0),  (W//2-148,5,296,100), border_radius=8)
    pygame.draw.rect(surf, AMAR,    (W//2-148,5,296,100), 2, border_radius=8)

    # badges de time
    # badge Palmeiras: verde
    pygame.draw.rect(surf,(10,100,10),(W//2-148,5,70,100), border_radius=8)
    # badge São Paulo: tricolor (vermelho + faixa preta + faixa branca)
    pygame.draw.rect(surf,(190,15,15),(W//2+78, 5,70,100), border_radius=8)
    pygame.draw.rect(surf,(15,15,15), (W//2+78,38,70,24))
    pygame.draw.rect(surf,(235,235,235),(W//2+78,54,70,16))

    sm = fG.render(str(g["gols_matheus"]), True, VERDE)
    sx = fG.render("×",                   True, BRANCO)
    sa = fG.render(str(g["gols_arthur"]), True, (255,100,100))
    surf.blit(sm, (W//2-128, 7))
    surf.blit(sx, (W//2- 16, 7))
    surf.blit(sa, (W//2+ 52, 7))

    nm = fP.render("MATHEUS", True, BRANCO)
    na = fP.render("ARTHUR",  True, BRANCO)
    surf.blit(nm, (W//2-148+5, 68))
    surf.blit(na, (W//2+78+5,  68))

    palm_txt = fP.render("PAL",  True, (200,255,200))
    spfc_txt = fP.render("SPF",  True, (255,160,160))
    surf.blit(palm_txt, (W//2-148+18, 84))
    surf.blit(spfc_txt, (W//2+78+22,  84))

    if g["estado"] == ST_AGUARDA:
        txt = fP.render(f"VEZ DE {nome_chutador(g).upper()} — clique para chutar", True, AMAR)
        surf.blit(txt, (W//2 - txt.get_width()//2, 110))


def desenhar_msg(surf, g):
    if g["msg_t"] <= 0 or not g["msg"]: return
    s  = fM.render(g["msg"], True, g["msg_cor"])
    sh = fM.render(g["msg"], True, PRETO)
    cx = W//2 - s.get_width()//2
    cy = H//2 - 85
    surf.blit(sh,(cx+2,cy+2)); surf.blit(s,(cx,cy))


def desenhar_barra(surf, prog):
    bx2 = W//2-150; by2 = H-16
    pygame.draw.rect(surf, CINZA, (bx2, by2, 300,10), border_radius=5)
    pygame.draw.rect(surf, AMAR,  (bx2, by2, int(300*prog),10), border_radius=5)
    t = fP.render("próximo turno...", True, (180,180,100))
    surf.blit(t, (W//2-t.get_width()//2, H-32))


def desenhar_tela_fim(surf, g):
    ov = pygame.Surface((W,H), pygame.SRCALPHA)
    ov.fill((0,0,0,190)); surf.blit(ov,(0,0))
    if g["gols_matheus"] >= META:
        nome, cor, sub = "MATHEUS", VERDE, "PALMEIRAS CAMPEÃO! 🏆"
    elif g["gols_arthur"] >= META:
        nome, cor, sub = "ARTHUR", (220,40,40), "SÃO PAULO CAMPEÃO! 🏆"
    else:
        nome, cor, sub = "EMPATE", AMAR, "Grande partida!"
    t1 = fG.render(f"{nome} VENCEU!", True, cor)
    t2 = fM.render(sub, True, AMAR)
    t3 = fM.render(f"Matheus {g['gols_matheus']}  ×  {g['gols_arthur']} Arthur", True, BRANCO)
    t4 = fP.render("R — reiniciar    ESC — sair", True, (180,180,180))
    for t, y in [(t1,H//2-110),(t2,H//2-55),(t3,H//2+5),(t4,H//2+68)]:
        surf.blit(t, (W//2 - t.get_width()//2, y))


# ─────────────────────────────── LOOP PRINCIPAL ─────────────────────────────
while True:
    clock.tick(FPS)

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                pygame.quit(); sys.exit()
            if ev.key == pygame.K_r and g["estado"] == ST_FIM:
                g = novo_estado(); torcida = Torcida(); particulas = Particulas()
        if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
            if g["estado"] == ST_AGUARDA:
                tocar(SOM_APITO)
                mx, my = pygame.mouse.get_pos()
                chutar(g, mx, my)

    # ── Atualização ──────────────────────────────────────────────────────────
    torcida.atualizar()
    particulas.atualizar()

    if g["msg_t"] > 0: g["msg_t"] -= 1
    if g["comem"]:
        g["comem_t"] += 1
        if g["comem_t"] > 110: g["comem"] = False
    if g["chutando"]:
        g["chute_t"] += 1
        if g["chute_t"] > 12: g["chutando"] = False

    # goleiro desliza suavemente para o alvo
    gx_diff = g["g_alvo"] - g["g_x"]
    g["g_x"] += gx_diff * 0.18

    if g["estado"] == ST_VOO:
        g["bx"] += g["vx"]
        g["by"] += g["vy"]
        g["vx"] *= 0.986
        g["vy"] *= 0.986
        # spin: a bola gira conforme se move
        g["spin"] += g["vx"] * 0.04
        # perspectiva: raio cresce conforme sobe
        prog = _clamp((BOLA_Y - g["by"]) / (BOLA_Y - GOL_T), 0, 1)
        g["braio"] = 11 + prog * 8

        res = checar_resultado(g)
        if res:
            aplicar_resultado(g, res)

    if g["estado"] == ST_RESULTADO:
        g["timer"] += 1
        g["msg_t"] = max(g["msg_t"], 1)
        # bola presa nas luvas do goleiro na defesa
        if g["result"] == "defesa":
            g["bx"] = g["g_x"]
            g["by"] = float(GOL_CY - 42)   # altura das luvas
            g["vx"] = 0.0; g["vy"] = 0.0
        if g["timer"] >= 100:
            g["chutador"] = 1 - g["chutador"]
            configurar_turno(g)

    # ── Desenho ──────────────────────────────────────────────────────────────
    desenhar_cenario(tela)
    torcida.desenhar(tela)
    desenhar_gol(tela)

    # Goleiro
    gol_palm = eh_palm(g)
    desenhar_jogador(tela, int(g["g_x"]), GOL_CY, not gol_palm, goleiro=True)

    # Bola
    desenhar_bola(tela, g["bx"], g["by"], g["braio"], g["spin"])

    # Partículas de gol
    particulas.desenhar(tela)

    # Chutador
    frame_c   = (g["comem_t"] // 8) % 2 if g["comem"] else 0
    chute_frm = g["chute_t"] if g["chutando"] else 0
    desenhar_jogador(tela, CHT_X, CHT_Y, gol_palm,
                     comem=g["comem"], frame=frame_c,
                     chutando=g["chutando"], chute_frame=chute_frm)

    # UI
    desenhar_placar(tela, g)
    if g["msg_t"] > 0:
        desenhar_msg(tela, g)
    if g["estado"] == ST_RESULTADO:
        desenhar_barra(tela, min(1.0, g["timer"]/100))
    if g["estado"] == ST_AGUARDA:
        mx, my = pygame.mouse.get_pos()
        desenhar_mira(tela, mx, my, g["bx"], g["by"])
    if g["estado"] == ST_FIM:
        desenhar_tela_fim(tela, g)

    # cursor customizado
    if g["estado"] != ST_FIM:
        mx, my = pygame.mouse.get_pos()
        circ(tela, AMAR, mx, my, 9, 2)
        pygame.draw.line(tela, AMAR,(mx-13,my),(mx+13,my),2)
        pygame.draw.line(tela, AMAR,(mx,my-13),(mx,my+13),2)

    pygame.display.flip()
