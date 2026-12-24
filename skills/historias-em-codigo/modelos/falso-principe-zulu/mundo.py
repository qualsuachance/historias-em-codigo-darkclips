# mundo.py : v3 — cenarios 3D de alto contraste (padrao das 13 referencias), trem animado, vagao em movimento, props 3D reais e pisos em z=0!
import os
from kit import *
import paisagem as L, natureza as N, joias as JO, verde as VD, pecas3 as PC, plano
from refina import chao4
tinta3 = lambda cor, nome, rug=.8: mat(nome, cor, rug=rug)

H_DIR = os.path.dirname(os.path.abspath(__file__))

def rg(s): return np.random.default_rng(s)

def terreno(ceu='ceu4_dia', giro=30, amb='#7C94F4', forca=.62, chao_cor='#B8885A', sol_cor='#FFE0B4', sol_f=4.6,
            pal=('#8E643C', '#B48854', '#D2AA72', '#E8C894')):
    mundo(ceu, amb=amb, forca=forca, rot=giro, chao=chao_cor)
    sol(plano.SOL, sol_f, sol_cor)
    m = chao4('terra', pal, 1.0, neb=('#E8B488', 60, 700, .70))
    n = 60; r = np.linspace(-1, 1, n); r = np.sign(r) * np.abs(r) ** 2.2 * 900
    X, Y = np.meshgrid(r, r); D = np.hypot(X, Y)
    Z = np.where(D > 35, np.sin(X * .022) * np.cos(Y * .018) * np.clip((D - 35) / 180, 0, 1) * 4.2, 0)
    V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(n * n).reshape(n, n)
    F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
    malha('chao', V, F, m, V[F.ravel()][:, :2], liso=True)
    for i, (d, h) in enumerate(((900, 68), (600, 34))): L.serra(('#8E6684', '#6E5A8A')[i], d, h, 0, 360, 20 + i)

def pedrinhas(area, n, seed=3):
    r = rg(seed); P = np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.zeros(n) - .006]
    pedras('seixos', P, r.uniform(.008, .022, n), seed, 1, pal=['#8A5A3A', '#B88454', '#6E422C', '#CCA070', '#7E5444'])

def quadro_mapa_eua_3d(cx=.35, cy=2.35, cz=1.88, tam=1.90):
    md = JO.MADE()
    for sx in (-tam * .42, tam * .42):
        caixa('posteM', (.11, .11, cz + tam * .52), (cx + sx, cy + .06, (cz + tam * .52) / 2), md, bis=.012)
    caixa('fundoM', (tam + .14, .06, tam + .14), (cx, cy + .04, cz), md, bis=.015)
    for d, p in (
        ((tam + .18, .09, .10), (cx, cy, cz + tam / 2 + .04)),
        ((tam + .18, .09, .10), (cx, cy, cz - tam / 2 - .04)),
        ((.10, .09, tam + .16), (cx - tam / 2 - .04, cy, cz)),
        ((.10, .09, tam + .16), (cx + tam / 2 + .04, cy, cz)),
    ):
        caixa('moldM', d, p, md, bis=.014)
    mapa_arq = os.path.join(H_DIR, 'tex', 'mapa_eua.png')
    PC.tela('mapa3d', [mapa_arq], lambda q: 0, (cx, cy - .005, cz), (tam, tam), mat_rug=.55)

# ---- 1. FACHADA EXTERNA DA IGREJA 1890 (S01) — porta REAL aberta mostrando o interior + vitrais coloridos! ----
def _igreja_fora():
    terreno('ceu4_dia', 35, amb='#86A0F4', forca=.66, chao_cor='#B89064', sol_cor='#FFE8BE', sol_f=4.6)
    for p, s in (((-6.5, 11, 0), 2.0), ((6.8, 12, 0), 2.1)): N.arvore(p, s, int(p[1]))
    branco = tinta3('#EFE6D8', 'igBr', .84); telh = tinta3('#7A3E30', 'igTl', .85); md = JO.MADE()
    ouro = mat('crOuro', '#E4B848', rug=.3, esp=.8)
    # parede frontal com ABERTURA REAL de porta (x=-0.82..0.82, z=0..2.45)
    caixa('igF_E', (2.28, .28, 4.2), (-1.96, 2.94, 2.1), branco, bis=.03)
    caixa('igF_D', (2.28, .28, 4.2), (1.96, 2.94, 2.1), branco, bis=.03)
    caixa('igF_T', (1.68, .28, 1.75), (0, 2.94, 3.325), branco, bis=.02)
    # paredes laterais e fundo do interior da igreja visivel pela porta aberta!
    caixa('igIn_F', (6.2, .28, 4.2), (0, 7.45, 2.1), tinta3('#C8B08E', 'igInF', .88), bis=0)
    for sx in (-3.0, 3.0): caixa('igIn_L', (.28, 4.6, 4.2), (sx, 5.2, 2.1), branco, bis=.02)
    # INTERIOR VISIVEL PELA PORTA: piso escuro, tapete vermelho, bancos de madeira, pulpito, vitral colorido e luz quente!
    caixa('igIn_Piso', (5.8, 4.5, .02), (0, 5.2, .01), tinta3('#6E4C32', 'igIp', .65), bis=0)
    caixa('igIn_Tap', (1.35, 4.4, .006), (0, 5.15, .022), tinta3('#9E2424', 'igIt', .90), bis=0)
    for by in (4.2, 5.4):
        for sx in (-1.45, 1.45):
            caixa('igIn_B', (1.4, .42, .46), (sx, by, .23), md, bis=.01)
            caixa('igIn_Be', (1.4, .08, .48), (sx, by + .18, .68), md, bis=.01)
    caixa('igIn_Pulp', (.82, .55, 1.02), (0, 6.55, .51), md, bis=.015)
    caixa('igIn_Vit', (1.05, .10, 1.85), (0, 7.28, 2.25), mat('igIv', '#E8B858', emi=.55), bis=0)
    caixa('igIn_CzV', (.09, .08, .85), (0, 7.18, 1.95), ouro, bis=.01)
    caixa('igIn_CzH', (.46, .08, .09), (0, 7.18, 2.10), ouro, bis=.01)
    luz((0, 4.8, 2.8), 160, '#FFD48C', .35)
    # telhado em duas aguas + torre + cruz
    V = [(-3.3, 2.7, 4.2), (3.3, 2.7, 4.2), (0, 2.7, 5.8), (-3.3, 7.7, 4.2), (3.3, 7.7, 4.2), (0, 7.7, 5.8)]
    malha('igTelh', V, [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], telh)
    caixa('igTorre', (1.7, 1.7, 2.2), (0, 3.8, 5.9), branco, bis=.03)
    caixa('igCruzV', (.12, .12, 1.1), (0, 3.8, 7.5), ouro, bis=.01)
    caixa('igCruzH', (.62, .12, .12), (0, 3.8, 7.65), ouro, bis=.01)
    # janelas laterais com vitral colorido e grade de madeira (sem estourar branco!)
    for jx in (-2.05, 2.05):
        caixa('igJan', (.82, .10, 1.42), (jx, 2.79, 2.05), mat(f'ij{jx}', '#5E8AB4', rug=.25, esp=.8), bis=.01)
        caixa('igJv', (.06, .14, 1.44), (jx, 2.77, 2.05), md, bis=.006)
        caixa('igJh', (.86, .14, .06), (jx, 2.77, 2.05), md, bis=.006)
        for jz in (2.78, 1.32): caixa('igJm', (.94, .16, .09), (jx, 2.77, jz), md, bis=.01)
    # moldura da porta + folhas abertas em madeira
    caixa('igMoldT', (1.82, .18, .12), (0, 2.79, 2.48), md, bis=.012)
    caixa('igPorE', (.78, .08, 2.42), (-1.12, 2.48, 1.21), md, (0, 0, -.65), bis=.015)
    caixa('igPorD', (.78, .08, 2.42), (1.12, 2.48, 1.21), md, (0, 0, .65), bis=.015)
    for cx in (-4.2, -3.0, 3.0, 4.2): caixa('cerP', (.10, .10, .95), (cx, 2.2, .475), branco, bis=.01)
    caixa('cerE', (2.2, .05, .08), (-3.6, 2.2, .72), branco, bis=.006)
    caixa('cerD', (2.2, .05, .08), (3.6, 2.2, .72), branco, bis=.006)
    pedrinhas((-5, 5, -3, 3), 1200, seed=1)
    JO.lampiao((-1.8, -.9, 0), s=1.2)
    JO.frente('trigo', [(2.1, -.8, .75), (-2.1, -.6, .68)])

# ---- 2. INTERIOR DA IGREJA (S02..S09) — luz dramatica, lambris, cacos de vidro reais + sapatos 3D no chao! ----
def _igreja_dentro():
    mundo('ceu4_dia', amb='#6E7EB8', forca=.44, chao='#7A624C')
    sol((-.45, .52, -.68), 1.6, '#FFE4B2', 2.0)
    luz((0, -.4, 3.5), 240, '#FFD898', .35, True)
    luz((-2.2, 1.2, 3.0), 110, '#A8C8FF', .4)
    luz((2.2, 1.2, 3.0), 110, '#FFD4A4', .4)
    par = tinta3('#DCC6A4', 'igP', .86); md = JO.MADE(); ouro = mat('igOu', '#E0B44A', rug=.25, esp=.88)
    caixa('funI', (14, .3, 6.8), (0, 3.8, 3.4), par, eixo=0, bis=0)
    for s in (-1, 1): caixa('ladI', (.3, 12, 6.8), (s * 5.8, -2.0, 3.4), par, eixo=1, bis=0)
    # lambris de madeira nas paredes + pilares entre os vitrais
    caixa('lamI', (14, .08, 1.15), (0, 3.62, .575), md, bis=.015)
    for px in (-3.6, -1.2, 1.2, 3.6): caixa('pilI', (.22, .16, 6.2), (px, 3.60, 3.1), md, bis=.015)
    malha('pisoI', [(-7, -8, 0), (7, -8, 0), (7, 3.7, 0), (-7, 3.7, 0)], [(0, 1, 2, 3)],
          mtex('pisoIg', 'parquet', (.42, .42), alt='parquet', fb=.25, rug=.46, tinta='#A88058', cor_mul=1.2),
          [(-7, -8), (7, -8), (7, 3.7), (-7, 3.7)])
    caixa('tapete', (1.50, 7.6, .004), (0, .1, .002), tinta3('#9E2424', 'tapR', .92), bis=0)
    # vitrais coloridos com moldura gotica + cruz dourada atras do pulpito
    for vx, cor in ((-2.4, '#FFD068'), (0.0, '#FFDC88'), (2.4, '#88C0FF')):
        caixa('vit', (1.15, .10, 2.25), (vx, 3.62, 2.65), mat(f'vit{vx}', cor, emi=1.15), bis=0)
        caixa('mvT', (1.30, .15, .12), (vx, 3.56, 3.80), md, bis=.012)
        caixa('mvB', (1.30, .15, .12), (vx, 3.56, 1.50), md, bis=.012)
        caixa('mvM', (.08, .12, 2.25), (vx, 3.56, 2.65), md, bis=.006)
    caixa('cruzV', (.10, .08, .95), (0, 3.45, 2.05), ouro, bis=.01)
    caixa('cruzH', (.52, .08, .10), (0, 3.45, 2.22), ouro, bis=.01)
    # lustre pendente no topo
    cil('lusC', .03, 1.2, (0, .8, 4.1), ouro, n=10)
    cil('lusA', .65, .08, (0, .8, 3.45), ouro, n=18)
    for cx in (-1.55, 1.55):
        cil('candP', .045, 1.65, (cx, 3.1, .825), ouro, n=12)
        cil('candV', .05, .22, (cx, 3.1, 1.72), mat('velaC', '#FFF6D8', emi=1.5), n=10)
    for by in (1.75, 2.75):
        for sx in (-2.5, 2.5):
            caixa('bAs', (2.1, .45, .07), (sx, by, .46), md, bis=.01)
            caixa('bEn', (2.1, .07, .52), (sx, by + .20, .74), md, bis=.01)
            for px in (-.90, .90): caixa('bPe', (.08, .38, .44), (sx + px, by, .22), md, bis=.008)
    caixa('pulp', (.90, .62, 1.05), (0, 2.95, .525), md, bis=.018)
    caixa('biblia', (.34, .26, .06), (0, 2.95, 1.08), tinta3('#6E1A18', 'bibR', .8), bis=.006)
    # par de sapatos 3D deixados ao lado do tapete!
    couro = mat('sapC', '#4A2C1A', rug=.45, esp=.5)
    for sy, rot in ((.62, .25), (.80, -.15)):
        caixa('sap3d', (.24, .11, .09), (-.92, sy, .045), couro, (0, 0, rot), bis=.02)
    # CACOS DE VIDRO 3D PONTIAGUDOS (triangulos especulares em 3 tons de garrafa — ZERO cara de confete!)
    r = rg(42)
    m_vids = [mat(f'vidG{k}', c, rug=.03, esp=1.0, emi=.08) for k, c in enumerate(('#A8E8D8', '#CBEFFF', '#6EBAA8'))]
    for i in range(46):
        gx = float(r.uniform(-.56, .56)); gy = float(r.uniform(.22, 1.48))
        sz = float(r.uniform(.045, .105)); ang = float(r.uniform(0, 6.28))
        tilt = float(r.uniform(-.25, .25))
        ca, sa = math.cos(ang), math.sin(ang)
        pts = [(gx + (px*ca - py*sa)*sz, gy + (px*sa + py*ca)*sz, .006 + max(0, pz*sz))
               for px, py, pz in ((-.9, -.4, 0), (.9, -.1, .15), (-.1, .8, .28 + abs(tilt)))]
        malha(f'caco{i}', pts, [(0, 1, 2)], m_vids[i % 3])
    JO.lampiao((-1.65, -1.15, 0), s=1.2)

# ---- 3. ESCRITORIO DO PASTOR (S10) — contraste quente/frio + saia frontal na mesa + carimbo 3D! ----
def _escritorio_pastor():
    mundo('ceu4_dia', amb='#6478B8', forca=.38, chao='#7E644C')
    sol((-.45, .55, -.68), 1.2, '#FFE0AA', 2.0)
    luz((-.4, .2, 1.8), 190, '#FFD488', .25, True)   # pool quente da luminaria na mesa
    luz((2.2, -1.0, 3.0), 100, '#9EC0FF', .45)       # contraste frio lateral
    par = tinta3('#5C4A3E', 'escP', .86); md = JO.MADE()
    caixa('funE', (12, .3, 5.8), (0, 3.0, 2.9), par, eixo=0, bis=0)
    for s in (-1, 1): caixa('ladE', (.3, 10, 5.8), (s * 4.8, -1.5, 2.9), par, eixo=1, bis=0)
    malha('pisoE', [(-6, -6, 0), (6, -6, 0), (6, 2.9, 0), (-6, 2.9, 0)], [(0, 1, 2, 3)],
          mtex('pisoEs', 'parquet', (.42, .42), alt='parquet', fb=.22, rug=.45, tinta='#B4926C', cor_mul=1.2),
          [(-6, -6), (6, -6), (6, 2.9), (-6, 2.9)])
    # estante fechada com laterais e fundo escuro
    caixa('estFun', (3.7, .06, 2.6), (0, 2.86, 1.55), tinta3('#3E281C', 'efE', .88), bis=0)
    for sx in (-1.82, 1.82): caixa('estLad', (.10, .38, 2.6), (sx, 2.70, 1.55), md, bis=.01)
    for pz in (.45, 1.1, 1.75, 2.4): caixa('estE', (3.6, .36, .07), (0, 2.70, pz), md, bis=.01)
    r = rg(19); cols = ['#9E342C', '#385A84', '#467A4A', '#C8983C', '#6A4478']
    for pz in (1.14, 1.79, 2.44):
        for bx in np.arange(-1.55, 1.6, .22):
            bh = float(r.uniform(.26, .42))
            caixa('liv', (.14, .24, bh), (float(bx), 2.70, pz + bh / 2), tinta3(cols[int(r.integers(0, 5))], f'lv{bx}{pz}', .85), bis=.006)
    # mesa com SAIA FRONTAL DE MADEIRA (oclusao 100% limpa das pernas do pastor!)
    caixa('mesE', (2.0, .74, .08), (0, .72, .84), md, bis=.014)
    caixa('saiaE', (1.84, .06, .74), (0, .42, .45), md, bis=.01)
    for sx in (-.86, .86):
        for sy in (-.28, .28): caixa('pMe', (.10, .10, .80), (sx, .72 + sy, .40), md, bis=.008)
    # props 3D na mesa: pilha de envelopes, folha, almofada de carimbo verde, luminaria de banqueiro
    caixa('papE', (.46, .34, .07), (-.42, .72, .915), tinta3('#F8F0DC', 'pp1', .85), bis=.004)
    caixa('lacre', (.07, .07, .016), (-.42, .72, .955), mat('lacR', '#C82824', rug=.4), bis=.003)
    caixa('papD', (.48, .36, .02), (.18, .72, .89), tinta3('#FFF8E4', 'pp2', .85), bis=.004)
    caixa('almC', (.20, .14, .035), (.58, .72, .898), mat('almM', '#2E9E48', rug=.6), bis=.006)
    cil('lumB', .12, .05, (-.72, .72, .905), mat('latB', '#D8A842', rug=.25, esp=.9), n=14)
    cil('lumH', .022, .30, (-.72, .72, 1.06), mat('latH', '#D8A842', rug=.25, esp=.9), n=10)
    caixa('lumC', (.26, .16, .10), (-.72, .72, 1.22), mat('lvG1', '#2E9E54', rug=.22, esp=.8, emi=.45), bis=.03)

# ---- 4. PRACA AMERICANA 1890 (S11..S12 com mapa; S21..S23 rua/casas sem mapa no centro!) ----
def _praca(com_mapa=True):
    terreno('ceu4_dia', 55, amb='#829CF6', forca=.68, chao_cor='#C29668', sol_cor='#FFE6BA', sol_f=4.6)
    N.trigo((-16, 16, 5.2, 26), 16000, 3)
    for p, s in (((-8.0, 16, 0), 2.0), ((8.2, 18, 0), 2.1), ((-1.5, 32, 0), 2.3)): N.arvore(p, s, int(p[1]))
    md = JO.MADE()
    for hx, hy, cor in ((-4.8, 7.5, '#C86E4B'), (4.8, 8.2, '#6C8EA4'), (.0, 11.5, '#D8A458')):
        caixa('casP', (3.6, 2.8, 3.2), (hx, hy, 1.6), tinta3(cor, f'cp{hx}', .85), bis=.04)
        caixa('casT', (4.0, 3.2, .35), (hx, hy, 3.35), md, bis=.03)
    if com_mapa:
        quadro_mapa_eua_3d(cx=.35, cy=2.35, cz=1.88, tam=1.90)
    N.caixote((-1.45, 1.25, 0), (.62, .48, .44), .12)
    N.caixote((1.55, 1.45, 0), (.58, .44, .40), -.18)
    JO.moedas((-1.35, 1.25, .45), s=1.35)
    pedrinhas((-6, 6, -5, 5), 1400, seed=7)
    JO.lampiao((-1.9, -.95, 0), s=1.25)
    JO.frente('trigo', [(2.1, -.8, .75), (-2.1, -.6, .70)])

# ---- 5. TEATRO / PALCO COM HOLOFOTE, BAMBOLINA E BAU DE DOACOES 3D (S13..S18) ----
def _teatro_palco():
    mundo('ceu4_noite', amb='#6E5484', forca=.32, chao='#6E4834')
    sol((-.35, .48, -.75), 1.1, '#FFD698', 2.0)
    luz((0, -.6, 3.4), 260, '#FFE4A8', .25, True)   # holofote dramatico central!
    luz((-2.2, -.5, 2.8), 110, '#FF9E68', .4)
    luz((2.2, -.5, 2.8), 110, '#A8B8FF', .4)
    cort = tinta3('#9E2028', 'cortV', .88); ouro = mat('tOu', '#E8B844', rug=.25, esp=.9); md = JO.MADE()
    caixa('funT', (12, .25, 6.0), (0, 3.0, 3.0), tinta3('#5E1018', 'ftV', .9), bis=0)
    for cx in np.arange(-4.2, 4.4, .55): cil('prega', .26, 5.8, (float(cx), 2.82, 2.9), cort, n=12)
    # bambolina superior com franja dourada
    caixa('bamb', (10, .30, .55), (0, .8, 3.55), cort, bis=.02)
    caixa('franja', (10, .32, .08), (0, .8, 3.25), ouro, bis=.01)
    malha('pisoT', [(-7, -7, 0), (7, -7, 0), (7, 2.9, 0), (-7, 2.9, 0)], [(0, 1, 2, 3)],
          mtex('pisoTe', 'parquet', (.42, .42), alt='parquet', fb=.25, rug=.42, tinta='#A8784A', cor_mul=1.2),
          [(-7, -7), (7, -7), (7, 2.9), (-7, 2.9)])
    for lx in (-1.6, -.8, .0, .8, 1.6):
        cil('focoL', .09, .10, (lx, -.95, .05), mat(f'fl{lx}', '#FFF0A8', emi=2.2), n=12)
    # bau de doacoes 3D + sacos de estopa 3D + pilhas de moedas douradas
    N.caixote((-1.45, 1.55, 0), (.70, .52, .50), .15)
    for sx, sy in ((-1.52, 1.55), (-1.28, 1.62)):
        torno('saco3d', [(.001, 0), (.18, 0), (.24, .18), (.16, .34), (.08, .38), (.14, .46), (.001, .46)],
              (sx, sy, .50), tinta3('#C89858', 'est3', .92), n=14)
    for mx, mh in ((-1.15, .14), (-1.02, .22), (1.35, .18)):
        cil('moedP', .08, mh, (mx, 1.48, .50 + mh / 2 if mx < 0 else mh / 2), ouro, n=14)
    N.caixote((1.45, 1.55, 0), (.65, .50, .46), -.15)

# ---- 6. REDACAO DE JORNAL 1890 (S19..S20, S43) — mural de cortica, relogio, saia na mesa, janela com grade! ----
def _redacao_jornal():
    mundo('ceu4_dia', amb='#6878B4', forca=.42, chao='#7E6850')
    sol((-.45, .55, -.70), 1.2, '#FFE0B2', 2.0)
    luz((-.5, .2, 1.9), 200, '#FFE49E', .28, True)
    luz((2.2, -.8, 3.0), 100, '#A8C4FF', .45)
    par = tinta3('#64705C', 'redP', .86); md = JO.MADE()
    caixa('funR', (12, .3, 5.8), (0, 3.0, 2.9), par, eixo=0, bis=0)
    caixa('lamR', (12, .08, 1.15), (0, 2.86, .575), md, bis=.012)
    for s in (-1, 1): caixa('ladR', (.3, 10, 5.8), (s * 4.8, -1.5, 2.9), par, eixo=1, bis=0)
    malha('pisoR', [(-6, -6, 0), (6, -6, 0), (6, 2.9, 0), (-6, 2.9, 0)], [(0, 1, 2, 3)],
          mtex('pisoRe', 'parquet', (.42, .42), alt='parquet', fb=.22, rug=.46, tinta='#B89C78', cor_mul=1.2),
          [(-6, -6), (6, -6), (6, 2.9), (-6, 2.9)])
    # janela com caixilhos de madeira (sem estourar branco!)
    caixa('janR', (1.7, .1, 1.8), (0, 2.86, 2.25), mat('jrL', '#FFF2CC', emi=.72), bis=0)
    caixa('jrV', (.07, .13, 1.8), (0, 2.82, 2.25), md, bis=.006)
    caixa('jrH', (1.7, .13, .07), (0, 2.82, 2.25), md, bis=.006)
    # mural de cortica com recortes a esquerda + relogio de parede a direita (igual referencias!)
    caixa('murM', (1.35, .08, 1.05), (-2.0, 2.84, 2.2), md, bis=.012)
    caixa('murC', (1.22, .09, .92), (-2.0, 2.83, 2.2), tinta3('#B88450', 'cortM', .92), bis=.006)
    for rx, rz in ((-2.3, 2.4), (-1.8, 2.3), (-2.1, 1.95)):
        caixa('rec', (.26, .10, .20), (rx, 2.82, rz), tinta3('#FAF2DE', f'rc{rx}', .85), (0, 0, .08), bis=.002)
    cil('relB', .34, .08, (2.0, 2.84, 2.45), md, (1.5708, 0, 0), n=18)
    cil('relF', .28, .09, (2.0, 2.83, 2.45), tinta3('#FAF6EC', 'rfC', .8), (1.5708, 0, 0), n=18)
    # pilhas de jornais + mesa com SAIA FRONTAL + luminaria de banqueiro + lupa afastada
    pap = tinta3('#F2EAD8', 'jorP', .88)
    for px, py, ph in ((-1.65, 2.1, .95), (1.55, 2.2, 1.15)):
        caixa('pilhaJ', (.52, .42, ph), (px, py, ph / 2), pap, (0, 0, .12), bis=.01)
    caixa('mesR', (1.95, .70, .08), (0, .70, .82), md, bis=.012)
    caixa('saiaR', (1.80, .06, .72), (0, .42, .44), md, bis=.01)
    for sx in (-.84, .84):
        for sy in (-.26, .26): caixa('pMr', (.08, .08, .78), (sx, .70 + sy, .39), md, bis=.008)
    cil('lumB2', .12, .05, (-.72, .70, .885), mat('latB2', '#D8A842', rug=.25, esp=.9), n=14)
    caixa('lumC2', (.26, .16, .10), (-.72, .70, 1.16), mat('lvG2', '#2E9E54', rug=.22, esp=.8, emi=.45), bis=.03)
    JO.lupa((.78, .70, .88), (0, 0, .4), 1.10)

# ---- 7. FARMACIA EXTERNA (S24) E INTERNA (S25..S29) ----
def _farmacia_fora():
    terreno('ceu4_dia', 75, amb='#849EF4', forca=.68, chao_cor='#B89066', sol_cor='#FFE6BA', sol_f=4.5)
    for p, s in (((-7.0, 12, 0), 2.0), ((7.2, 13, 0), 2.1)): N.arvore(p, s, int(p[1]))
    verd = tinta3('#4A746A', 'faEx', .84); md = JO.MADE()
    caixa('faCorpo', (6.0, 4.2, 3.8), (0, 4.8, 1.9), verd, bis=.04)
    caixa('faTeto', (6.5, 4.6, .35), (0, 4.8, 3.95), md, bis=.03)
    caixa('faVit', (2.0, .12, 1.4), (-1.55, 2.68, 1.55), mat('fvL', '#E6F4F0', emi=.8), bis=.01)
    caixa('faToldo', (2.3, .75, .14), (-1.55, 2.38, 2.42), tinta3('#C83A32', 'fto', .85), (.35, 0, 0), bis=.015)
    caixa('faPor', (1.35, .16, 2.25), (.85, 2.68, 1.125), mat('fpL', '#FFEAC0', emi=1.1), bis=0)
    caixa('faPl', (2.2, .12, .70), (0, 2.62, 3.15), tinta3('#F4ECD8', 'fpl', .8), bis=.015)
    caixa('crFv', (.12, .16, .42), (0, 2.58, 3.15), tinta3('#2E9E48', 'cfv', .7), bis=.006)
    caixa('crFh', (.42, .16, .12), (0, 2.58, 3.15), tinta3('#2E9E48', 'cfh', .7), bis=.006)
    pedrinhas((-5, 5, -3, 3), 1200, seed=8)
    JO.lampiao((-1.8, -.9, 0), s=1.2)

def _farmacia_dentro():
    mundo('ceu4_dia', amb='#6E82B4', forca=.46, chao='#8E765E')
    sol((-.40, .55, -.70), 1.3, '#FFE4B4', 2.0)
    luz((0, -.4, 3.2), 210, '#FFE0A2', .3, True)
    luz((1.8, 1.0, 2.8), 110, '#A8D4FF', .4)
    par = tinta3('#4A6E66', 'farP', .86); md = JO.MADE(); ouro = mat('fOu', '#D8A842', rug=.25, esp=.9)
    caixa('funF', (14, .3, 6.2), (0, 3.2, 3.1), par, eixo=0, bis=0)
    for s in (-1, 1): caixa('ladF', (.3, 11, 6.2), (s * 5.5, -2.0, 3.1), par, eixo=1, bis=0)
    malha('pisoF', [(-7, -8, 0), (7, -8, 0), (7, 3.1, 0), (-7, 3.1, 0)], [(0, 1, 2, 3)],
          mtex('pisoFa', 'parquet', (.42, .42), alt='parquet', fb=.22, rug=.42, tinta='#C4A886', cor_mul=1.25),
          [(-7, -8), (7, -8), (7, 3.1), (-7, 3.1)])
    # estante de boticario indo ate o topo (elimina parede vazia!) com garrafas torneadas
    for vx in (-2.2, -.7, .8, 2.4): caixa('divF', (.08, .34, 2.8), (vx, 2.95, 2.35), md, bis=.008)
    for pz in (1.20, 1.85, 2.50, 3.15): caixa('prat', (5.4, .34, .06), (.1, 2.95, pz), md, bis=.01)
    r = rg(99); cores_f = ['#1A54B8', '#B84A18', '#52B868', '#E0B438', '#C84238', '#8A52B8']
    for pz in (1.23, 1.88, 2.53, 3.18):
        for fx in np.arange(-1.95, 2.25, .40):
            fh = float(r.uniform(.20, .32)); fr = float(r.uniform(.045, .068))
            torno('frasco', [(.001, 0), (fr, 0), (fr, fh*.65), (fr*.45, fh*.80), (fr*.45, fh), (.001, fh)],
                  (float(fx), 2.92, pz), mat(f'fr{fx}{pz}', cores_f[int(r.integers(0, 6))], rug=.12, esp=.9), n=12)
    # balcao mais baixo (z=0.80) para farmaceutico aparecer do peito pra cima + caixa registradora + frascos cobalto!
    caixa('balcao', (3.0, .68, .78), (.35, 1.65, .39), md, bis=.018)
    caixa('tampoB', (3.12, .76, .06), (.35, 1.65, .81), tinta3('#E8DAC0', 'tbF', .55), bis=.012)
    caixa('reg3d', (.38, .30, .30), (-.72, 1.65, .99), ouro, bis=.02)
    # 2 frascos de agua oxigenada 3D azul-cobalto no balcao
    cob = mat('cob3d', '#1A4CB8', rug=.08, esp=.95)
    for fx in (.55, .74):
        torno('fCob', [(.001, 0), (.055, 0), (.055, .17), (.025, .21), (.025, .26), (.001, .26)], (fx, 1.55, .84), cob, n=12)
    # lampada pendente no topo
    cil('lfC', .025, 1.0, (.2, 1.0, 3.7), ouro, n=10)
    torno('lfA', [(.04, .22), (.26, .04), (.28, 0), (.001, 0)], (.2, 1.0, 3.05), mat('lfG', '#FFF0B4', emi=1.4), n=16)
    JO.lupa((-1.75, -1.0, .06), (0, 0, .4), 1.3)

# ---- 8. ESTACAO DE TREM ANIMADO (S30, S32, S33) + JANELA DO VAGAO EM MOVIMENTO (S31) ----
def _estacao_trem(animar_trem=False):
    terreno('ceu4_por', 190, amb='#8E74BA', forca=.58, chao_cor='#B06E48', sol_cor='#FFC688', sol_f=4.8)
    md = JO.MADE()
    pd = mtex('platP', 'paver', (.45, .45), alt='paver', fb=.40, rug=.85, tinta='#CEB89E', cor_mul=1.2)
    caixa('plat', (18, 3.8, .12), (0, .6, -.06), pd, bis=.015)  # topo EXATO z=0.000!
    ferro = mat('ferroT', '#323642', rug=.40, esp=.7)
    for ty in (2.85, 3.65): caixa('trilho', (38, .08, .08), (0, ty, -.02), ferro, bis=.008)
    for tx in range(-14, 15, 1): caixa('dorm', (.18, 1.25, .06), (tx, 3.25, -.05), md, bis=.008)
    # trem agrupado sob parent vazio para poder ANIMAR andando nos trilhos em S30!
    trem_grp = vazio('trem_grp', (0, 0, 0))
    loc_cor = mat('locC', '#242A38', rug=.38, esp=.65); ouro = mat('locO', '#D8A844', rug=.28, esp=.85); ver = tinta3('#A62E28', 'locV', .75)
    cx_loc = 1.6
    for ob in (
        cil('caldeira', .68, 3.2, (cx_loc, 3.25, 1.30), loc_cor, (0, 1.5708, 0), n=18),
        caixa('cabine', (1.45, 1.48, 1.65), (cx_loc - 2.1, 3.25, 1.60), ver, bis=.03),
        caixa('tetoC', (1.65, 1.62, .12), (cx_loc - 2.1, 3.25, 2.47), loc_cor, bis=.015),
        cil('chamine', .20, .85, (cx_loc + 1.05, 3.25, 2.30), loc_cor, n=14),
        cil('farol', .22, .16, (cx_loc + 1.66, 3.25, 1.40), mat('farL', '#FFF0A8', emi=2.2), (0, 1.5708, 0), n=14),
        caixa('vagao', (3.8, 1.45, 1.55), (cx_loc - 5.0, 3.25, 1.45), tinta3('#3C5C78', 'vagC', .78), bis=.03),
    ): ob.parent = trem_grp
    for rx in (cx_loc - 2.2, cx_loc - 1.0, cx_loc + .2, cx_loc + 1.1):
        r1 = cil('roda', .42, .14, (rx, 2.58, .38), ferro, (1.5708, 0, 0), n=16); r1.parent = trem_grp
        r2 = cil('aro', .22, .16, (rx, 2.56, .38), ouro, (1.5708, 0, 0), n=14); r2.parent = trem_grp
    for wx in (cx_loc - 6.0, cx_loc - 4.8, cx_loc - 3.6):
        jv = caixa('janV', (.58, 1.50, .55), (wx, 3.25, 1.60), mat('jvL', '#FFE49E', emi=1.1), bis=.01); jv.parent = trem_grp
    if animar_trem:
        chaves(trem_grp, 'location', [(1564, (-1.8, 0, 0)), (1624, (4.2, 0, 0))])
    for px in (-4.2, 4.2):
        cil('posteE', .09, 3.8, (px, 2.2, 1.9), md, n=12)
        caixa('luzP', (.26, .26, .32), (px, 2.2, 3.85), mat('lpE', '#FFE29C', emi=1.8), bis=.02)
    N.caixote((-2.4, -.95, 0), (.64, .48, .44), .16)
    JO.lampiao((-2.35, -.95, .44), s=1.15)

def _vagao_viagem():
    """S31: Janela do vagao em movimento (estilo railroad q29-30!) com paisagem deslizando rapido atras!"""
    terreno('ceu4_por', 200, amb='#9478BC', forca=.62, chao_cor='#B06E48', sol_cor='#FFC688', sol_f=4.8)
    md = JO.MADE(); azul = tinta3('#2E4C6A', 'vagEx', .78); ouro = mat('vgO', '#D8A844', rug=.28, esp=.85)
    # parede externa do vagao em y=0.65 com abertura de janela limpa no centro (x=-0.58..0.58, z=1.05..2.05)
    caixa('vgEsq', (3.5, .14, 3.4), (-2.33, .65, 1.5), azul, bis=.015)
    caixa('vgDir', (3.5, .14, 3.4), (2.33, .65, 1.5), azul, bis=.015)
    caixa('vgBai', (1.20, .14, 1.25), (0, .65, .45), azul, bis=.015)
    caixa('vgCim', (1.20, .14, 1.20), (0, .65, 2.65), azul, bis=.015)
    # moldura dourada/madeira da janela
    for d, p in (((1.26, .18, .08), (0, .65, 2.06)), ((1.26, .18, .08), (0, .65, 1.04)),
                 ((.08, .18, 1.06), (-.60, .65, 1.55)), ((.08, .18, 1.06), (.60, .65, 1.55))):
        caixa('vgM', d, p, md, bis=.01)
    caixa('vgFai', (8.0, .16, .08), (0, .64, .92), ouro, bis=.006)
    # fundo escuro interno do vagao atras do personagem? Nao — ceu aberto pela janela oposta com postes passando!
    pais_grp = vazio('pais_grp', (0, 0, 0))
    for px in range(-8, 36, 4):
        p_ = cil('postV', .10, 4.2, (px, 5.5, 2.1), md, n=10); p_.parent = pais_grp
    chaves(pais_grp, 'location', [(1612, (0, 0, 0)), (1668, (-24, 0, 0))])

# ---- 9. CELA (S34..S37), TERRENO BALDIO (S38..S40) E ESTRADA (S41..S42, S44) ----
def _cela_prisao():
    mundo('ceu4_noite', amb='#485888', forca=.34, chao='#565460')
    sol((-.40, .50, -.70), 1.2, '#A8C4FF', 2.0)
    luz((-1.2, -.9, 2.4), 190, '#FFD488', .25, True)   # lampiao quente no corredor
    luz((0, 2.4, 2.8), 140, '#9EC0FF', .35)            # luz lunar azul da janela
    pd = mtex('pedCela', 'paver', (.45, .45), alt='paver', fb=.50, rug=.90, tinta='#8A8894', cor_mul=1.1)
    caixa('funC', (12, .35, 5.8), (0, 3.1, 2.9), pd, eixo=0, bis=0)
    for s in (-1, 1): caixa('ladC', (.35, 10, 5.8), (s * 4.5, -1.5, 2.9), pd, eixo=1, bis=0)
    malha('pisoC', [(-6, -6, 0), (6, -6, 0), (6, 3.0, 0), (-6, 3.0, 0)], [(0, 1, 2, 3)], pd,
          [(-6, -6), (6, -6), (6, 3.0), (-6, 3.0)])
    caixa('janC', (1.1, .12, .85), (.0, 2.92, 2.75), mat('jcL', '#B8D4FF', emi=1.4), bis=0)
    ferro = mat('gradeF', '#242630', rug=.42, esp=.70)
    for gx in (-.32, .0, .32): cil('gj', .022, .90, (gx, 2.86, 2.75), ferro, n=8)
    md = JO.MADE()
    caixa('bCela', (1.6, .55, .42), (-1.2, 2.45, .21), md, bis=.015)
    cil('caneca', .07, .12, (-.8, 2.45, .48), mat('canM', '#C8D0DC', rug=.3, esp=.85), n=12)
    for gx in np.arange(-2.55, 2.9, .34): cil('grade', .026, 4.4, (float(gx), .65, 2.2), ferro, n=10)
    for gz in (.08, 1.05, 2.25, 3.60): caixa('trav', (6.0, .08, .08), (0, .65, gz), ferro, bis=.008)
    JO.cadeado((.55, .58, 1.05), s=1.35)
    JO.lampiao((-1.6, -.75, 0), s=1.2)

def _terreno_baldio():
    terreno('ceu4_dia', 120, amb='#8A9CE0', forca=.66, chao_cor='#8E6846', sol_cor='#FFE2B2', sol_f=4.4,
            pal=('#6B4A2E', '#8A623E', '#A87C50', '#C49A6C'))
    for p, s in (((-7.5, 14, 0), 1.9), ((7.8, 16, 0), 2.0), ((1.0, 28, 0), 2.2)): N.arvore(p, s, int(p[1]))
    barro = mat('barroM', '#6E4B2E', rug=.94); buraco = mat('buracoM', '#2C1E14', rug=.96)
    # buracos afastados para y >= 2.25 (ZERO ator pisando em cima de buraco!) com borda elevada
    for bx, by, br in ((-1.7, 2.35, .52), (.1, 2.30, .58), (1.8, 2.40, .50), (-.7, 3.3, .56), (1.1, 3.4, .52)):
        cil('bur', br, .004, (bx, by, .002), buraco, n=16)
        torno('monte', [(.001, .36), (.22, .30), (.44, .12), (.55, 0), (.001, 0)], (bx + .62, by + .22, 0), barro, n=14)
    md = JO.MADE()
    for cx in range(-5, 6, 2): caixa('cPost', (.12, .12, 1.15), (cx, 4.8, .575), md, bis=.01)
    caixa('cTrav', (11.0, .06, .10), (0, 4.8, .85), md, bis=.008)
    pedrinhas((-7, 7, -5, 5), 1400, seed=15)
    N.caixote((-2.1, -.9, 0), (.58, .44, .38), .22)
    JO.frente('seco', [(2.0, -.9, .60), (-2.2, -.7, .55)])

def _estrada_fim():
    terreno('ceu4_por', 235, amb='#967CC4', forca=.62, chao_cor='#B86E4A', sol_cor='#FFC484', sol_f=4.8)
    N.trigo((-18, 18, 6.0, 30), 20000, 19)
    for p, s in (((-6.5, 12, 0), 2.0), ((6.8, 14, 0), 2.1), ((-4.0, 26, 0), 2.2), ((5.0, 28, 0), 2.2)):
        N.arvore(p, s, int(p[1]))
    caixa('estC', (2.6, 36.0, .004), (0, 14.0, .002), mat('estradaT', '#A66E44', rug=.92), bis=0)
    pd = mtex('portP', 'paver', (.45, .45), alt='paver', fb=.45, rug=.88, tinta='#B4A494', cor_mul=1.15)
    md = JO.MADE()
    for sx in (-1.95, 1.95):
        caixa('pilP', (.42, .42, 2.35), (sx, .4, 1.175), pd, bis=.025)
        caixa('capP', (.52, .52, .14), (sx, .4, 2.40), pd, bis=.02)
    # cercas conectadas aos pilares (nao ficam mais soltos!)
    caixa('cerE2', (3.2, .08, .12), (-3.7, .4, 1.15), md, bis=.01)
    caixa('cerD2', (3.2, .08, .12), (3.7, .4, 1.15), md, bis=.01)
    pedrinhas((-7, 7, -4, 8), 1200, seed=21)
    JO.frente('seco', [(2.1, -.8, .65), (-2.1, -.7, .60)])

S01 = _igreja_fora
S02 = S03 = S04 = S05 = S06 = S07 = S08 = S09 = _igreja_dentro
S10 = _escritorio_pastor
S11 = S12 = lambda: _praca(True)
S13 = S14 = S15 = S16 = S17 = S18 = _teatro_palco
S19 = S20 = S43 = _redacao_jornal
S21 = S22 = S23 = lambda: _praca(False)
S24 = _farmacia_fora
S25 = S26 = S27 = S28 = S29 = _farmacia_dentro
S30 = lambda: _estacao_trem(True)
S31 = _vagao_viagem
S32 = S33 = lambda: _estacao_trem(False)
S34 = S35 = S36 = S37 = _cela_prisao
S38 = S39 = S40 = _terreno_baldio
S41 = S42 = S44 = _estrada_fim
