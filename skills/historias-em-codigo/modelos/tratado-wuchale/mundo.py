# mundo.py : cenarios 3D de O Tratado de Wuchale (v3) — incluindo painel 3D do Mapa da Africa atras de Menelik!
import os
from kit import *
import paisagem as L, natureza as N, joias as JO, verde as VD, pecas3 as PC, plano
from refina import chao4
tinta3 = lambda cor, nome, rug=.8: mat(nome, cor, rug=rug)

H_DIR = os.path.dirname(os.path.abspath(__file__))

def rg(s): return np.random.default_rng(s)

def terreno(ceu='ceu4_dia', giro=30, amb='#7C94F4', forca=.65, chao_cor='#C9724E', sol_cor='#FFE0B4', sol_f=4.6):
    mundo(ceu, amb=amb, forca=forca, rot=giro, chao=chao_cor)
    sol(plano.SOL, sol_f, sol_cor)
    m = chao4('terra', ('#9E6234', '#C68A48', '#E2B470', '#F4D498'), 1.0, neb=('#EEAA7A', 60, 700, .72))
    n = 60; r = np.linspace(-1, 1, n); r = np.sign(r) * np.abs(r) ** 2.2 * 900
    X, Y = np.meshgrid(r, r); D = np.hypot(X, Y)
    Z = np.where(D > 35, np.sin(X * .022) * np.cos(Y * .018) * np.clip((D - 35) / 180, 0, 1) * 4.5, 0)
    V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(n * n).reshape(n, n)
    F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
    malha('chao', V, F, m, V[F.ravel()][:, :2], liso=True)
    for i, (d, h) in enumerate(((900, 75), (600, 40))): L.serra(('#A05E7A', '#7C588E')[i], d, h, 0, 360, 10 + i)
    rocha = L.estrato('rocha', 'estratos_fogo', (.02, .05), neb=('#F0A880', 80, 700, .58))
    for x, y, raio, h, s in ((-140, 310, 68, 56, 3), (155, 380, 82, 66, 7), (25, 520, 75, 58, 12)):
        L.mesa((x, y, -2), raio, h, rocha, seed=s)

def pedrinhas(area, n, seed=3):
    r = rg(seed); P = np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.zeros(n) - .005]
    pedras('seixos', P, r.uniform(.010, .028, n), seed, 1, pal=['#A85834', '#D28652', '#7E3E2C', '#E4AA76', '#945444'])

def mesa_tratado(cx=0.0, cy=1.05, com_papeis=True):
    md = JO.MADE()
    caixa('tampo', (1.9, .85, .09), (cx, cy, .86), md, eixo=0, bis=.015)
    for sx in (-.82, .82):
        for sy in (-.32, .32):
            caixa('perna', (.10, .10, .82), (cx + sx, cy + sy, .41), md, bis=.01)
    if com_papeis:
        pg = tinta3('#F7EBD0', 'pergaminho', .85)
        caixa('docE', (.52, .38, .016), (cx - .38, cy - .02, .915), pg, (0, 0, .06), bis=.004)
        caixa('docD', (.52, .38, .016), (cx + .38, cy - .02, .915), pg, (0, 0, -.05), bis=.004)
    cil('tinteiro', .055, .10, (cx, cy + .12, .95), mat('tinta', '#282634', rug=.3, esp=.6), n=16)

def bandeira_etiopia(x, y, z=0, h=4.2):
    md = JO.MADE()
    cil('mastroE', .045, h, (x, y, z + h / 2), md, n=12)
    for i, cor in enumerate(('#2E8B45', '#F2C53D', '#D63832')):
        caixa(f'bandE{i}', (1.35, .035, .28), (x + .70, y, z + h - .22 - i * .28), tinta3(cor, f'be{i}', .8), bis=.005)

def bandeira_italia(x, y, z=0, h=4.0):
    md = JO.MADE()
    cil('mastroI', .045, h, (x, y, z + h / 2), md, n=12)
    for i, cor in enumerate(('#2E8B45', '#F4F2EE', '#D63832')):
        caixa(f'bandI{i}', (.42, .035, .84), (x + .24 + i * .42, y, z + h - .48), tinta3(cor, f'bi{i}', .8), bis=.005)

def quadro_mapa_3d(cx=.30, cy=2.25, cz=1.88, tam=1.95):
    """Painel de madeira 3D integrado ao cenario com o mapa vintage da Africa atras do personagem"""
    md = JO.MADE()
    # postes de madeira fincados no chao
    for sx in (-tam * .42, tam * .42):
        caixa('posteM', (.11, .11, cz + tam * .52), (cx + sx, cy + .06, (cz + tam * .52) / 2), md, bis=.012)
    # chapa traseira e moldura chanfrada
    caixa('fundoM', (tam + .14, .06, tam + .14), (cx, cy + .04, cz), md, bis=.015)
    for d, p in (
        ((tam + .18, .09, .10), (cx, cy, cz + tam / 2 + .04)),
        ((tam + .18, .09, .10), (cx, cy, cz - tam / 2 - .04)),
        ((.10, .09, tam + .16), (cx - tam / 2 - .04, cy, cz)),
        ((.10, .09, tam + .16), (cx + tam / 2 + .04, cy, cz)),
    ):
        caixa('moldM', d, p, md, bis=.014)
    # textura do mapa estilizado pintado em aquarela/pergaminho
    mapa_arq = os.path.join(H_DIR, 'tex', 'mapa_africa.png')
    PC.tela('mapa3d', [mapa_arq], lambda q: 0, (cx, cy - .005, cz), (tam, tam), mat_rug=.55)

# ---- Locacoes compartilhadas ----
def _planalto():
    terreno('ceu4_dia', 45)
    N.trigo((-16, 16, 3.8, 26), 20000, 2)
    for p, s in (((-8.5, 20, 0), 2.0), ((7.5, 22, 0), 2.1), ((.5, 36, 0), 2.3)): N.arvore(p, s, int(p[1]))
    bandeira_etiopia(-3.4, 5.0, 0, 4.4)
    bandeira_italia(2.4, 5.0, 0, 4.2)
    mesa_tratado(0.0, 1.05)
    pedrinhas((-6, 6, -5, 4), 1400, seed=4)
    N.caixote((-1.35, -.75, 0), (.60, .44, .38), .14); JO.lampiao((-1.32, -.78, .38), s=1.15)
    JO.frente('trigo', [(2.1, -.8, .85), (2.4, -.4, .95), (-2.1, -.4, .75)])

def _salao():
    mundo('ceu4_dia', amb='#A8B8EE', forca=.80, chao='#B8A088')
    sol((-.45, .55, -.68), 1.8, '#FFE6BE', 2.0)
    luz((-1.8, -1.2, 3.4), 160, '#FFD496', .25, True)
    luz((2.2, -1.6, 3.0), 150, '#FFE4BC', .35)
    luz((0, 1.5, 3.8), 140, '#FFF0D6', .5)
    par = tinta3('#4E7A8C', 'salaoP', .85); rod = tinta3('#F0E2C4', 'salaoR', .7); md = JO.MADE()
    caixa('fun', (16, .3, 6.5), (0, 3.2, 3.25), par, eixo=0, bis=0)
    for s in (-1, 1): caixa('lado', (.3, 12, 6.5), (s * 6.5, -2.5, 3.25), par, eixo=1, bis=0)
    caixa('rodape', (16, .08, .36), (0, 3.02, .18), rod, eixo=0, bis=.02)
    for x in np.arange(-6.0, 6.2, 1.2):
        caixa('pil', (.12, .08, 6.0), (x, 3.02, 3.0), tinta3('#3F6676', 'pilB', .85), bis=.01)
    malha('piso', [(-8, -9, 0), (8, -9, 0), (8, 3.1, 0), (-8, 3.1, 0)], [(0, 1, 2, 3)],
          mtex('pisoB', 'parquet', (.42, .42), alt='parquet', fb=.25, rug=.45, tinta='#D8C4A8', cor_mul=1.4),
          [(-8, -9), (8, -9), (8, 3.1), (-8, 3.1)])
    for qx in (-1.4, 1.4):
        caixa('moldQ', (1.2, .08, .9), (qx, 3.02, 2.25), md, bis=.015)
        caixa('telaQ', (1.02, .09, .72), (qx, 3.01, 2.25), tinta3('#E8D4A8', 'tq', .85), bis=.005)
    for jx in (-3.6, 3.6):
        caixa('jan', (1.6, .1, 2.0), (jx, 3.03, 2.35), mat('janB', '#FFF2CC', emi=1.2), bis=0)
        caixa('moldJ', (1.75, .14, .10), (jx, 2.98, 3.38), md, bis=.01)
        caixa('moldJb', (1.75, .14, .10), (jx, 2.98, 1.32), md, bis=.01)
    for sx in (-2.5, 2.5):
        torno('vaso', [(.001, 0), (.22, 0), (.30, .45), (.33, .50), (.24, .50), (.20, .42), (.001, .42)],
              (sx, 2.4, 0), mat('vasoC', '#D89668', rug=.6), n=20)
        VD.capim(np.array([[sx, 2.4, .46]], float), np.array([.95]), 5 + int(sx > 0),
                 ('#3E8A44', '#5CA850', '#2F6E3A', '#8AC45E'), (26, 34), .032, .045)
    bandeira_etiopia(-2.3, 2.6, 0, 3.2)
    bandeira_italia(1.4, 2.6, 0, 3.2)
    mesa_tratado(0.0, 1.05)
    N.caixote((-2.1, -1.2, 0), (.65, .52, .50), .18)
    JO.lupa((-1.95, -1.15, .56), (0, 0, .5), 1.35)
    JO.lampiao((2.0, -1.1, 0), s=1.25)

def _patio(com_cartas=True):
    terreno('ceu4_dia', 110, amb='#8CA0EC', forca=.68)
    pd = mtex('pedraC', 'paver', (.45, .45), alt='paver', fb=.45, rug=.88, tinta='#DCC8AE', cor_mul=1.25)
    caixa('muro', (14, .45, 1.1), (0, 4.2, .55), pd, eixo=0, bis=.03)
    for cx in (-4.2, -1.4, 1.4, 4.2): cil('colC', .26, 4.2, (cx, 4.2, 2.1), pd, n=18)
    caixa('vigaC', (10.2, .65, .40), (0, 4.2, 4.3), pd, eixo=0, bis=.03)
    for p, s in (((-7.5, 16, 0), 1.9), ((8.0, 18, 0), 2.0)): N.arvore(p, s, int(p[1]))
    bandeira_etiopia(-3.2, 3.4, 0, 4.2)
    pedrinhas((-6, 6, -5, 4), 1400, seed=9)
    if com_cartas:
        md = JO.MADE()
        caixa('mesC', (1.1, .65, .08), (0.35, 1.25, .82), md, bis=.012)
        for sx in (-.44, .44):
            for sy in (-.22, .22):
                caixa('pC', (.08, .08, .78), (0.35 + sx, 1.25 + sy, .39), md, bis=.01)
    JO.rolo_corda((-1.55, -.85, 0), .24, 1.15)
    JO.frente('seco', [(1.85, -.95, .55), (-2.1, -.75, .50)])

def _adua():
    terreno('ceu4_por', 200, amb='#9880C8', forca=.62, chao_cor='#B86646', sol_cor='#FFC88C', sol_f=4.8)
    N.trigo((-18, 18, 6.5, 28), 20000, 7)
    for p, s in (((-9.0, 18, 0), 1.8), ((9.5, 20, 0), 2.0), ((2.0, 30, 0), 2.2)): N.arvore(p, s, int(p[1]))
    bandeira_etiopia(2.6, 4.5, 0, 4.6)
    bandeira_italia(-3.4, 2.4, 0, 3.8)
    pedrinhas((-8, 8, -6, 6), 1600, seed=13)
    N.caixote((-2.3, -1.1, 0), (.70, .55, .50), .25)
    JO.binoculo((-2.25, -1.05, .56), (0, 0, -.35), 1.4)
    JO.cantil((2.1, -1.2, .12), (0, 0, .4), 1.3)
    JO.frente('seco', [(2.4, -.9, .65), (-2.6, -.7, .55)])

def _mirante(com_mapa=True):
    terreno('ceu4_dia', 15, amb='#829CF8', forca=.70, sol_cor='#FFE8BC', sol_f=4.8)
    N.trigo((-18, 18, 4.8, 28), 22000, 11)
    for p, s in (((-7.2, 16, 0), 2.0), ((7.6, 18, 0), 2.1), ((-1.5, 32, 0), 2.3)): N.arvore(p, s, int(p[1]))
    bandeira_etiopia(2.0, 2.4, 0, 4.5)
    if com_mapa:
        quadro_mapa_3d(cx=.30, cy=2.25, cz=1.88, tam=1.95)
    pedrinhas((-6, 6, -5, 5), 1400, seed=17)
    JO.flor((-1.6, -.9, 0), s=1.4)
    JO.frente('trigo', [(2.0, -.8, .80), (-2.1, -.6, .70)])

A1 = A2 = _planalto
B1 = B2 = B3 = B4 = B5 = B6 = _salao
C1 = C2 = lambda: _patio(True)
C3 = C4 = lambda: _patio(False)
D1 = D2 = D3 = D4 = _adua
E1 = lambda: _mirante(True)
E2 = lambda: _mirante(True)
