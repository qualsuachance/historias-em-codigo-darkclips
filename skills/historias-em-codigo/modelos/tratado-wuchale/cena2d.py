# cena2d.py : v3 — ZERO palavras soltas/coloridas na tela, apenas ? e !, props simbolicos limpos e mapa 3D no cenario!
from ajuda import *
from ator25 import Ator2 as Ator, turma
import elenco, plano, bonecos
from bonecos import EL, D, terno, cartola, quepe, redondo, pol, ret, cur, el, F, S, TR, gl

# ------------------------------------------------------------------ Coroa Imperial de Menelik II
def coroa_imperial(c, p):
    c.save(); c.translate(0, -.04)
    dom = cur([(-.36, .04), (-.38, -.26), (-.18, -.44), (0, -.48), (.18, -.44), (.38, -.26), (.36, .04)], True)
    c.drawPath(dom, F('#A61C1C', 1, gl((-.36, -.4), (.36, 0), ['#D6322E', '#9E1818', '#5E0C0C'], [0, .5, 1])))
    c.drawPath(dom, S(.035, TR))
    cr = pol([(-.40, .06), (-.42, -.16), (-.26, -.08), (-.16, -.28), (0, -.12),
              (.16, -.28), (.26, -.08), (.42, -.16), (.40, .06)])
    c.drawPath(cr, F('#F2C53D', 1, gl((-.40, 0), (.40, 0), ['#FFF0A0', '#F2C53D', '#B88414'], [0, .45, 1])))
    c.drawPath(cr, S(.034, TR))
    for gx, gy, cor in ((-.22, -.02, '#2E9E48'), (0, -.03, '#E83A32'), (.22, -.02, '#2E9E48')):
        c.drawPath(el(gx, gy, .038, .038), F(cor)); c.drawPath(el(gx, gy, .038, .038), S(.014, TR))
    c.drawLine(0, -.48, 0, -.64, S(.034, '#F2C53D'))
    c.drawLine(-.07, -.56, .07, -.56, S(.034, '#F2C53D'))
    c.restore()

bonecos.HAT['coroa'] = coroa_imperial
bonecos.YH['coroa'] = -.30

EL['menelik'] = D(EL['otis'], roupa=lambda *a: terno(*a, cor=('#FF6B5A', '#D92B24', '#9E1A16', '#5E0C0A')), chapeu='coroa')
EL['italiano'] = D(EL['juiz2'], roupa=lambda *a: terno(*a, cor=('#5674A8', '#2F4A7D', '#1E3156', '#101B33')), chapeu='cartola')
EL['sold_it1'] = D(EL['func'], roupa=lambda *a: terno(*a, cor=('#6A86B8', '#3F5D92', '#263C66', '#14223D')), chapeu='quepe')
EL['sold_it2'] = D(EL['leitor'], roupa=lambda *a: terno(*a, cor=('#7C96BE', '#4E6B98', '#32486C', '#1A2840')), chapeu='quepe')
EL['europeu'] = D(EL['juiz'], roupa=lambda *a: terno(*a, cor=('#8E74B8', '#5E4688', '#3F2D60', '#24183A')), chapeu='coco')
EL['etiope1'] = D(EL['sold'], roupa=lambda *a: terno(*a, cor=('#F5D77F', '#D8AE3E', '#A17C1E', '#5C440C')))
EL['etiope2'] = D(EL['sold2'], roupa=lambda *a: terno(*a, cor=('#72B86A', '#448C3E', '#2A6026', '#163814')))
EL['etiope3'] = D(EL['trab2'], roupa=lambda *a: terno(*a, cor=('#E89A58', '#C46C28', '#8C4614', '#4E2408')))

GUERREIROS = ['etiope1', 'etiope2', 'etiope3', 'fazend', 'trab2', 'barba']

# ------------------------------------------------------------------ Props 2D puramente visuais (SEM textos escritos!)
def prop_pena(c, s, q, mao='D'):
    h = s.J[mao]; sg = 1 if mao == 'D' else -1
    c.save(); c.translate(float(h[0]), float(h[1])); c.scale(.58, .58); c.rotate(sg * (-25 + 8 * math.sin(q * .45)))
    c.drawLine(0, 0, sg * .12, .32, S(.034, TR)); c.drawLine(0, 0, sg * .12, .32, S(.018, '#F4ECD8'))
    pl = cur([(0, 0), (-sg * .10, -.16), (-sg * .03, -.40), (sg * .08, -.44), (sg * .10, -.20), (sg * .02, -.02)], True)
    c.drawPath(pl, F('#FFFDF5')); c.drawPath(pl, S(.026, TR))
    c.restore()

def prop_papel_simbolo(c, s, q, mao='D', cor='#2E9E48', tipo='paz'):
    """folha de tratado com selo visual (verde=acordo livre, vermelho=armadilha) — SEM palavras escritas!"""
    h = s.J[mao]; dx = .24 if mao == 'D' else -.24
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) - .10); c.rotate(5 * math.sin(q * .2))
    r = ret(-.21, -.25, .21, .25, .025)
    c.drawPath(r, F('#FFF5DC')); c.drawPath(r, S(.028, TR))
    for ly in (-.14, -.06, .02): c.drawLine(-.14, ly, .14, ly, S(.014, '#9C8A6E'))
    # selo de cera colorido embaixo
    c.drawPath(el(0, .13, .068, .068), F(cor)); c.drawPath(el(0, .13, .068, .068), S(.018, TR))
    if tipo == 'paz':
        # pequeno check / brilho dourado no selo verde
        c.drawLine(-.03, .13, -.005, .16, S(.018, '#FFF8D4')); c.drawLine(-.005, .16, .035, .10, S(.018, '#FFF8D4'))
    else:
        # pequeno X escuro no selo vermelho (golpe)
        c.drawLine(-.03, .10, .03, .16, S(.018, '#FFF8D4')); c.drawLine(-.03, .16, .03, .10, S(.018, '#FFF8D4'))
    c.restore()

def prop_fuzil(c, s, q):
    h = s.J['D']
    c.save(); c.translate(float(h[0]) + .06, float(h[1])); c.rotate(18)
    c.drawLine(-.18, .28, .48, -.46, S(.060, TR))
    c.drawLine(-.18, .28, .12, -.06, S(.040, '#8B5A2B'))
    c.drawLine(.12, -.06, .48, -.46, S(.030, '#5A6270'))
    c.restore()

def prop_lanca_escudo(c, s, q):
    he, hd = s.J['E'], s.J['D']
    c.save(); c.translate(float(hd[0]) + .10, float(hd[1])); c.rotate(8 + 4 * math.sin(q * .3))
    c.drawLine(0, .50, 0, -.92, S(.042, TR)); c.drawLine(0, .50, 0, -.92, S(.024, '#9E6830'))
    ponta = pol([(0, -1.14), (-.09, -.88), (.09, -.88)])
    c.drawPath(ponta, F('#D8E0EC')); c.drawPath(ponta, S(.024, TR))
    c.restore()
    c.save(); c.translate(float(he[0]) - .04, float(he[1]))
    c.drawPath(el(0, 0, .26, .26), F('#B87432')); c.drawPath(el(0, 0, .26, .26), S(.034, TR))
    c.drawPath(el(0, 0, .13, .13), F('#E8BE48')); c.drawPath(el(0, 0, .13, .13), S(.020, TR))
    c.restore()

def desenha_carta_recusada(Q, q, q0=548):
    """envelope lacrado devolvido com carimbo X vermelho (sem palavra escrita!)"""
    t = q - q0
    if t < 0: return
    u = min(1., t / 12.)
    px = 640 - 110 * u; py = 1020 - 25 * math.sin(u * math.pi); rot = -10 * u
    Q.pinta(lambda c: _carta_draw(c, px, py, rot, q >= q0 + 8, q - (q0 + 8)))

def _carta_draw(c, x, y, rot, carimbada, tc):
    c.save(); c.translate(x, y); c.scale(.68, .68); c.rotate(rot)
    r = ret(-150, -98, 150, 98, 10)
    c.drawPath(r, F('#FFF6E0')); c.drawPath(r, S(10, TR))
    c.drawPath(pol([(-148, -96), (0, 18), (148, -96)], False), S(9, '#8E7858'))
    c.drawPath(el(0, 14, 24, 24), F('#D92B24')); c.drawPath(el(0, 14, 24, 24), S(6, TR))
    if carimbada:
        ks = salta(tc, 1., .3, .5)
        c.save(); c.scale(ks, ks); c.rotate(-8)
        c.drawLine(-70, -55, 70, 55, S(20, '#D92222'))
        c.drawLine(-70, 55, 70, -55, S(20, '#D92222'))
        c.restore()
    c.restore()

def desenha_tratado_rasgado(Q, q, q_rasgo=651):
    p, z, f = proj(q, (-.35, .60, 1.15))
    if z < .3: return
    cx, cy = float(p[0]), float(p[1])
    t = max(0, q - q_rasgo)
    sep = min(165, t * 14) if q >= q_rasgo else 0
    ang = min(22, t * 2.2) if q >= q_rasgo else 0
    Q.pinta(lambda c: _rasgo_draw(c, cx, cy, sep, ang, q >= q_rasgo, t))

def _rasgo_draw(c, cx, cy, sep, ang, rasgou, t):
    c.save(); c.translate(cx - sep * .65, cy); c.rotate(-ang)
    esq = pol([(-140, -105), (0, -105), (-14, -52), (10, 0), (-12, 52), (0, 105), (-140, 105)])
    c.drawPath(esq, F('#FFF4D6')); c.drawPath(esq, S(9, TR))
    for ly in (-55, -10, 35, 72): c.drawLine(-115, ly, -22, ly, S(6, '#9C8A6E'))
    c.restore()
    c.save(); c.translate(cx + sep * .65, cy); c.rotate(ang)
    dir_ = pol([(0, -105), (140, -105), (140, 105), (0, 105), (-12, 52), (10, 0), (-14, -52)])
    c.drawPath(dir_, F('#FFF4D6')); c.drawPath(dir_, S(9, TR))
    for ly in (-55, -10, 35, 72): c.drawLine(22, ly, 115, ly, S(6, '#9C8A6E'))
    c.restore()
    if rasgou and t < 24:
        r = random.Random(7)
        for i in range(10):
            vx = r.uniform(-16, 16) * t; vy = r.uniform(-18, -4) * t + .7 * t * t
            c.save(); c.translate(cx + vx, cy + vy); c.rotate(t * r.uniform(-15, 15))
            c.drawPath(ret(-14, -10, 14, 10, 2), F('#FFF4D6')); c.drawPath(ret(-14, -10, 14, 10, 2), S(4, TR))
            c.restore()

# ------------------------------------------------------------------ Cenas A1..A2 (pes='fixo' cravados no chao!)
@uma
def _A1():
    m = Ator('menelik', [(0, (-.52, 1.68))], {
        0: dict(E=(-.42, .75), D=(.42, .75), r=24),
        22: dict(E=(-.52, .35), D=(.50, .30), cab=8, r=32),
        42: dict(E=(-.60, -.15), D=(.60, -.15), inc=-4, ramp=4),
    }, [(0, 'calmo'), (22, 'duvida'), (42, 'susto')], 0, 62, U=.64, sem=1,
        olhar=[(0, (.52, 1.68, 1.15)), (22, (.35, 1.05, .95))])
    it = Ator('italiano', [(0, (.52, 1.68))], {
        0: dict(E=(-.58, .28), D=(.42, .75), r=-28, fr=12),
        24: dict(E=(-.66, .20), fr=14, cab=-6),
        44: dict(E=(-.52, .25), fr=4, inc=5),
    }, [(0, 'foco'), (24, 'esperto'), (44, 'uau')], 0, 62, U=.62, sem=4,
        frente=lambda c, s, q: prop_pena(c, s, q, 'E'),
        olhar=[(0, (.35, 1.05, .95)), (40, None)])
    return m, it

def A1(Q, q):
    m, it = _A1(); pinta(Q, q, [m, it])
    if q >= 24: exclama(Q, q, (-.52, 1.68, 2.12), 24, txt='?', cor='#FFE04A', esc=1.15)

@uma
def _A2():
    m = Ator('menelik', [(50, (-.58, 1.68))], {
        50: dict(E=(-.60, -.25), D=(.60, -.25), r=12),
        75: dict(E=(-.80, -.68), D=(.80, -.68), inc=4, ramp=3),
    }, [(50, 'susto'), (75, 'furia')], 50, 136, U=.64, sem=1, olhar=[(50, (.65, 1.68, 1.35)), (75, None)])
    it = Ator('italiano', [(50, (.68, 1.68))], {
        50: dict(E=(-.42, .30), D=(.42, .30), r=-22),
        77: dict(E=(-.70, -.50), D=(.70, -.50), inc=-6, ramp=4),
    }, [(50, 'esperto'), (77, 'susto')], 50, 136, U=.62, sem=4)
    return m, it

def A2(Q, q):
    m, it = _A2(); pinta(Q, q, [m, it])
    poeira(Q, q, (0, 1.6, .3), 1.6, 75)
    if 75 <= q < 89:
        t = q - 75; p, _, _ = proj(q, (0, 1.6, 1.4))
        Q.estrela(float(p[0]), float(p[1]), 260 * (1 - t / 14), '#FFDD88', 1, t * 9, 8)
    if q >= 77: exclama(Q, q, (.68, 1.68, 2.35), 77, txt='!', cor='#FFE04A', esc=1.3)

# ------------------------------------------------------------------ Cenas B1..B6 (atras da mesa em y=1.68, pes='passo' com sombra real!)
def _atores_salao(q0, q1, gest_m, exp_m, gest_i, exp_i, fm=None, fi=None):
    m = Ator('menelik', [(q0, (-.90, 1.68))], gest_m, exp_m, q0, q1, U=.64, sem=2, frente=fm, olhar=[(q0, (.90, 1.68, 1.35))])
    it = Ator('italiano', [(q0, (.90, 1.68))], gest_i, exp_i, q0, q1, U=.62, sem=6, frente=fi, olhar=[(q0, (-.90, 1.68, 1.35))])
    return m, it

@uma
def _B1():
    return _atores_salao(126, 198,
        {126: dict(E=(-.42, .80), D=(.55, .35), r=24), 165: dict(D=(.72, .05), fr=6)}, [(126, 'calmo'), (165, 'sorri')],
        {126: dict(E=(-.55, .35), D=(.42, .80), r=-24), 165: dict(E=(-.72, .05), fr=6)}, [(126, 'sorri'), (165, 'feliz')])

def B1(Q, q):
    m, it = _B1(); pinta(Q, q, [m, it])

@uma
def _B2():
    m = Ator('menelik', [(186, (-.48, 1.68))], {
        186: dict(E=(-.42, .75), D=(.55, .30), r=28, fr=10),
        207: dict(D=(.62, .26), fr=12),
        224: dict(D=(.78, .22), fr=6, r=36, ramp=4),
    }, [(186, 'foco'), (222, 'feliz')], 186, 262, U=.64, sem=2,
        frente=lambda c, s, q: prop_pena(c, s, q, 'D') if q < 222 else None,
        olhar=[(186, (0, 1.05, .95)), (224, (.48, 1.68, 1.35))])
    it = Ator('italiano', [(186, (.48, 1.68))], {
        186: dict(E=(-.55, .30), D=(.42, .75), r=-28, fr=10),
        207: dict(E=(-.62, .26), fr=12),
        224: dict(E=(-.78, .22), fr=6, r=-36, ramp=4),
    }, [(186, 'sorri'), (222, 'feliz')], 186, 262, U=.62, sem=6,
        frente=lambda c, s, q: prop_pena(c, s, q, 'E') if q < 222 else None,
        olhar=[(186, (0, 1.05, .95)), (224, (-.48, 1.68, 1.35))])
    return m, it

def B2(Q, q):
    m, it = _B2(); pinta(Q, q, [m, it])
    if 226 <= q < 240:
        t = q - 226; p, _, _ = proj(q, (0, 1.68, 1.05))
        Q.estrela(float(p[0]), float(p[1]), 140 * (1 - t / 14), '#FFF4B8', 1, t * 8, 6)

@uma
def _B3():
    return _atores_salao(250, 328,
        {250: dict(E=(-.45, .60), D=(.62, -.25), r=20), 290: dict(D=(.70, -.40), cab=-4)},
        [(250, 'orgulho'), (290, 'sorri')],
        {250: dict(E=(-.45, .65), D=(.45, .65), r=-35)}, [(250, 'calmo')],
        fm=lambda c, s, q: prop_papel_simbolo(c, s, q, 'D', '#2E9E48', 'paz'))

def B3(Q, q):
    m, it = _B3(); pinta(Q, q, [m, it])

@uma
def _B4():
    return _atores_salao(316, 396,
        {316: dict(E=(-.45, .55), D=(.72, -.35), r=8), 350: dict(D=(.76, -.48), E=(-.55, .15), cab=5)},
        [(316, 'feliz'), (350, 'orgulho')],
        {316: dict(E=(-.42, .70), D=(.42, .70), r=-24)}, [(316, 'calmo')],
        fm=lambda c, s, q: prop_papel_simbolo(c, s, q, 'D', '#2E9E48', 'paz'))

def B4(Q, q):
    m, it = _B4(); pinta(Q, q, [m, it])

@uma
def _B5():
    return _atores_salao(384, 466,
        {384: dict(E=(-.42, .75), D=(.42, .75), r=24)}, [(384, 'calmo')],
        {384: dict(E=(-.62, -.25), D=(.42, .65), r=-12), 443: dict(E=(-.74, -.45), D=(.50, .15), inc=5, ramp=4)},
        [(384, 'esperto'), (443, 'uau')],
        fi=lambda c, s, q: prop_papel_simbolo(c, s, q, 'E', '#E02E24', 'golpe'))

def B5(Q, q):
    m, it = _B5(); pinta(Q, q, [m, it])

@uma
def _B6():
    return _atores_salao(454, 534,
        {454: dict(E=(-.48, .30), D=(.48, .30), r=12), 477: dict(E=(-.62, -.25), D=(.62, -.25), inc=-5, cab=8, ramp=4)},
        [(454, 'duvida'), (477, 'susto'), (505, 'confuso')],
        {454: dict(E=(-.40, .25), D=(.40, .25), r=-24)}, [(454, 'esperto')])

def B6(Q, q):
    m, it = _B6(); pinta(Q, q, [m, it])
    if q >= 476: exclama(Q, q, (-.95, 1.68, 2.45), 476, txt='?', cor='#FFE04A', esc=1.35)

# ------------------------------------------------------------------ Cenas C1..C4 (pes='passo' com sombra real, frente=0!)
@uma
def _C1():
    eu = Ator('europeu', [(524, (1.05, .80))], {
        524: dict(E=(-.45, .55), D=(.42, .75), r=-28),
        543: dict(E=(-.85, -.15), D=(.45, .60), cab=-6, inc=-4, ramp=4),
    }, [(524, 'neutro'), (543, 'ordem')], 524, 592, U=.62, sem=7, olhar=[(524, (-.35, .60, 1.35))])
    m = Ator('menelik', [(524, (-.35, .60))], {
        524: dict(E=(-.42, .75), D=(.65, .15), r=22),
        548: dict(D=(.45, .55), cab=6),
    }, [(524, 'calmo'), (548, 'duvida')], 524, 592, U=.64, sem=3, olhar=[(524, (1.05, .80, 1.35))])
    return m, eu

def C1(Q, q):
    m, eu = _C1(); pinta(Q, q, [m, eu])
    desenha_carta_recusada(Q, q, 543)

@uma
def _C2():
    m = Ator('menelik', [(580, (-.35, .60))], {
        580: dict(E=(-.42, .40), D=(.42, .40), r=6, cab=8),
        608: dict(E=(-.62, -.28), D=(.62, -.28), inc=-5, cab=0, ramp=4),
        633: dict(E=(-.45, .10), D=(.45, .10), fr=6, cab=-5),
    }, [(580, 'duvida'), (608, 'susto'), (633, 'bravo')], 580, 646, U=.64, sem=3, olhar=[(580, None)])
    return m

def C2(Q, q):
    m = _C2(); pinta(Q, q, [m])
    if q < 610: desenha_carta_recusada(Q, q, 543)
    if q >= 608: exclama(Q, q, (-.35, .60, 2.48), 608, txt='!', cor='#FF5442', esc=1.35)

@uma
def _C3():
    m = Ator('menelik', [(634, (-.35, .60))], {
        634: dict(E=(-.24, .18), D=(.24, .18), r=0, fr=6),
        646: dict(E=(-.88, -.10), D=(.88, -.10), fr=-3, inc=4, ramp=3),
        675: dict(E=(-.78, -.35), D=(.78, -.35), inc=-3),
    }, [(634, 'bravo'), (646, 'furia')], 634, 698, U=.64, sem=3, olhar=[(634, None)])
    return m

def C3(Q, q):
    m = _C3(); pinta(Q, q, [m])
    desenha_tratado_rasgado(Q, q, 646)
    poeira(Q, q, (-.35, .60, .1), .9, 646)

@uma
def _C4():
    m = Ator('menelik', [(686, (-.35, .60))], {
        686: dict(E=(-.52, .30), D=(.52, .30), r=0),
        701: dict(E=(-.88, -.78), D=(.88, -.78), ramp=3),
        715: dict(E=(-.82, -.62), D=(.82, -.62)),
    }, [(686, 'furia'), (701, 'grita')], 686, 742, U=.66, sem=3, fala=(701, 725), olhar=[(686, None)])
    return m

def C4(Q, q):
    m = _C4(); pinta(Q, q, [m])

# ------------------------------------------------------------------ Cenas D1..D4 (pes='passo' com sombra real!)
@uma
def _D1():
    gen = Ator('italiano', [(730, (-2.2, .7)), (800, (-.9, .7))], {730: dict(E=(-.45, .45), D=(.72, -.45), r=55)}, [(730, 'orgulho'), (768, 'esperto')], 730, 800, U=.62, sem=5)
    s1 = Ator('sold_it1', [(730, (-3.1, 1.4)), (800, (-1.8, 1.4))], {730: dict(D=(.62, .10), r=55)}, [(730, 'sorri')], 730, 800, U=.60, sem=8, frente=prop_fuzil)
    s2 = Ator('sold_it2', [(730, (-2.6, .0)), (800, (-1.3, .0))], {730: dict(D=(.62, .10), r=55)}, [(730, 'calmo')], 730, 800, U=.60, sem=9, frente=prop_fuzil)
    return gen, s1, s2

def D1(Q, q):
    gen, s1, s2 = _D1(); pinta(Q, q, [gen, s1, s2])

def _exercito_etiope(q0, q1):
    pos_ex = [
        (1.6, 2.5, 0), (2.4, 2.9, 0), (3.2, 2.4, 0), (0.9, 3.2, 0),
        (1.9, 3.8, 0), (2.9, 4.0, 0), (0.1, 4.2, 0), (3.8, 3.3, 0),
        (-0.6, 4.8, 0), (1.1, 5.0, 0), (2.5, 5.2, 0), (4.1, 4.5, 0),
        (-1.2, 5.8, 0), (0.4, 6.0, 0), (1.8, 6.2, 0), (3.4, 5.9, 0),
    ]
    return turma(GUERREIROS, pos_ex, q0, q1, [(q0, ['ordem', 'furia', 'bravo']), (880, ['grita', 'feliz', 'orgulho'])],
                 sem=4, U=.60, alvo=(-1.2, .9, 1.3))

@uma
def _D2():
    gen = Ator('italiano', [(788, (-1.2, .8))], {788: dict(r=50), 817: dict(E=(-.65, -.35), D=(.65, -.35), r=35)}, [(788, 'esperto'), (817, 'susto')], 788, 856, U=.62, sem=5)
    s1 = Ator('sold_it1', [(788, (-2.2, 1.5))], {788: dict(D=(.52, .15), r=50)}, [(788, 'duvida'), (820, 'susto')], 788, 856, U=.60, sem=8, frente=prop_fuzil)
    s2 = Ator('sold_it2', [(788, (-1.8, .0))], {788: dict(D=(.52, .15), r=50)}, [(788, 'duvida'), (822, 'medo')], 788, 856, U=.60, sem=9, frente=prop_fuzil)
    m = Ator('menelik', [(788, (2.2, 1.8)), (856, (1.2, 1.5))], {788: dict(E=(-.50, .15), D=(.80, -.55), r=-40)}, [(788, 'ordem'), (817, 'furia')], 788, 856, U=.65, sem=1, frente=prop_lanca_escudo)
    return gen, s1, s2, m, _exercito_etiope(788, 856)

def D2(Q, q):
    gen, s1, s2, m, ex = _D2(); pinta(Q, q, ex + [gen, s1, s2, m])
    if q >= 817: exclama(Q, q, (-1.2, .8, 2.30), 817, txt='!', cor='#FF5442', esc=1.35)

@uma
def _D3():
    m = Ator('menelik', [(844, (1.1, 1.5)), (906, (.1, 1.2))], {
        844: dict(E=(-.70, .20), D=(.90, -.15), r=-15),
        866: dict(E=(-.78, .12), D=(.96, -.22), r=-10, ramp=3),
    }, [(844, 'furia'), (866, 'grita'), (888, 'orgulho')], 844, 906, U=.66, sem=1, frente=prop_lanca_escudo)
    g1 = Ator('etiope1', [(844, (2.0, 2.2)), (906, (1.0, 1.9))], {844: dict(E=(-.60, .10), D=(.75, -.40), r=-25)}, [(844, 'furia')], 844, 906, U=.62, sem=3, frente=prop_lanca_escudo)
    g2 = Ator('etiope2', [(844, (-.5, 2.4)), (906, (-1.1, 2.1))], {844: dict(E=(-.60, .10), D=(.75, -.40), r=-15)}, [(844, 'ordem')], 844, 906, U=.62, sem=7, frente=prop_lanca_escudo)
    return m, g1, g2, _exercito_etiope(844, 906)

def D3(Q, q):
    m, g1, g2, ex = _D3(); pinta(Q, q, ex + [g1, g2, m])
    poeira(Q, q, (.4, 1.4, .05), 1.4, 866)

@uma
def _D4():
    gen = Ator('italiano', [(894, (-1.4, .9)), (954, (-4.4, 1.2))], {894: dict(E=(-.80, -.65), D=(.80, -.65), r=-85)}, [(894, 'grita')], 894, 954, U=.62, sem=5)
    s1 = Ator('sold_it1', [(894, (-2.3, 1.6)), (954, (-5.2, 1.9))], {894: dict(E=(-.75, -.60), D=(.75, -.60), r=-85)}, [(894, 'medo')], 894, 954, U=.60, sem=8)
    s2 = Ator('sold_it2', [(894, (-2.0, .1)), (954, (-4.9, .3))], {894: dict(E=(-.75, -.60), D=(.75, -.60), r=-85)}, [(894, 'grita')], 894, 954, U=.60, sem=9)
    return gen, s1, s2

def D4(Q, q):
    gen, s1, s2 = _D4(); pinta(Q, q, [gen, s1, s2])
    poeira(Q, q, (-2.0, 1.0, .05), 1.5, 898)
    poeira(Q, q, (-3.2, 1.1, .05), 1.5, 922)

# ------------------------------------------------------------------ Cenas E1..E2 (pes='passo' com sombra real!)
@uma
def _E1():
    m = Ator('menelik', [(944, (-.55, .75))], {
        944: dict(E=(-.45, .60), D=(.75, -.35), r=18),
        980: dict(D=(.82, -.50), cab=-4, r=10),
    }, [(944, 'orgulho'), (980, 'feliz')], 944, 1014, U=.62, sem=2, olhar=[(944, (.30, 2.25, 1.95)), (978, None)])
    return m

def E1(Q, q):
    m = _E1(); pinta(Q, q, [m])

@uma
def _E2():
    m = Ator('menelik', [(1002, (-.45, .70))], {
        1002: dict(E=(-.82, -.62), D=(.82, -.62), r=0, ramp=4),
        1018: dict(E=(-.80, -.52), D=(.80, -.52)),
    }, [(1002, 'feliz')], 1002, 1064, U=.64, sem=2, olhar=[(1002, None)])
    pos_povo = [
        (-2.2, 2.8, 0), (-1.3, 3.2, 0), (1.7, 3.1, 0), (2.6, 2.7, 0),
        (-2.8, 4.0, 0), (2.2, 4.1, 0), (3.1, 3.8, 0),
    ]
    povo = turma(GUERREIROS, pos_povo, 1002, 1064, [(1002, ['feliz', 'uau', 'orgulho'])],
                 sem=6, U=.58, alvo=(-.45, .7, 1.3))
    return m, povo

def E2(Q, q):
    m, povo = _E2(); pinta(Q, q, povo + [m])
    confete(Q, q, 1007, (-.2, .90, 2.25), n=50)
