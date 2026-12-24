# cena2d.py : v3 — cabelo ruivo cacheado natural (estilo referencia pink!), props 3/4 de alto detalhe, expressões ricas e 44 planos auditados!
from ajuda import *
from ator25 import Ator2 as Ator, turma
import elenco, plano, bonecos
from bonecos import EL, D, terno, cartola, quepe, redondo, pol, ret, cur, el, F, S, TR, gl
from elenco import casaca_v

# ------------------------------------------------------------------ Cabelo ruivo cacheado natural (estilo referencia pink q47-51 — ZERO cara de coroa!)
def cabelo_cacheado_ruivo(c, p):
    c.save()
    cachos = [
        (-.38, -.16, .16), (-.32, -.32, .17), (-.16, -.44, .18), (.00, -.48, .19),
        (.16, -.44, .18), (.32, -.32, .17), (.38, -.16, .16),
        (-.20, -.26, .14), (.00, -.30, .15), (.20, -.26, .14),
    ]
    # 1a passada: contorno externo unico contínuo
    for x, y, r in cachos:
        c.drawPath(el(x, y, r + .032, r + .032), F(TR))
    # 2a passada: preenchimento ruivo natural com degrade quente
    grad = F('#D85A24', 1, gl((-.35, -.58), (.35, -.08), ['#F69044', '#D85A24', '#9E3210'], [0, .52, 1]))
    for x, y, r in cachos:
        c.drawPath(el(x, y, r, r), grad)
    # 3a passada: arcos sutis de volume + brilhos de luz
    for pts in ([(-.26, -.36), (-.18, -.42), (-.10, -.36)], [(-.06, -.42), (.04, -.48), (.14, -.42)], [(.16, -.36), (.24, -.40), (.30, -.32)]):
        c.drawPath(cur(pts, False), S(.016, '#8A280C', .55))
    c.drawPath(cur([(-.18, -.48), (.00, -.54), (.16, -.48)], False), S(.015, '#FFC278', .65))
    c.restore()

bonecos.HAT['cabelo_ruivo'] = cabelo_cacheado_ruivo
bonecos.YH['cabelo_ruivo'] = 0.0

EL['tipotip'] = D(
    cab='#D85A24', cab2='#9E3210',
    chapeu='cabelo_ruivo',
    roupa=lambda *a: casaca_v(*a, cor=('#D654A8', '#9B2474', '#68144E', '#3A0A2C'), col='#F6D264'),
    w=(.255, .330), h=.98, perna=.11,
    bigode=('#B83A14', .92, 'guidao'),
    barba=None,
)

EL['pastor'] = D(EL['juiz'], roupa=lambda *a: terno(*a, cor=('#5A5E70', '#383C4C', '#222634', '#10121A')), chapeu='cartola')
EL['jornalista'] = D(EL['leitor'], roupa=lambda *a: terno(*a, cor=('#C89E64', '#98723E', '#6A4C24', '#3C2810')), chapeu='coco')
EL['farmaceutico'] = D(EL['func'], roupa=lambda *a: terno(*a, cor=('#F4F6FA', '#DCE2EC', '#B0B8C8', '#687082')))
EL['policial1'] = D(EL['sold'], roupa=lambda *a: terno(*a, cor=('#5674A8', '#2F4A7D', '#1E3156', '#101B33')), chapeu='quepe')
EL['policial2'] = D(EL['sold2'], roupa=lambda *a: terno(*a, cor=('#6482B4', '#38548A', '#223862', '#12203A')), chapeu='quepe')
EL['cidadao1'] = D(EL['fazend'], roupa=lambda *a: terno(*a, cor=('#7AB86E', '#4C8A42', '#2E5E28', '#183416')))
EL['cidadao2'] = D(EL['trab2'], roupa=lambda *a: terno(*a, cor=('#E4A456', '#BA7A2E', '#845218', '#4A2C0A')))
EL['cidadao3'] = D(EL['barba'], roupa=lambda *a: terno(*a, cor=('#6EA6B8', '#42788A', '#285260', '#142E38')))
EL['cidadao4'] = D(EL['moderna'], roupa=lambda *a: terno(*a, cor=('#E67C6E', '#BA4E42', '#843028', '#4A1814')))

POVO = ['cidadao1', 'cidadao2', 'cidadao3', 'cidadao4', 'jornalista', 'pastor']

# Expressoes exageradas no nivel das referencias (olhos anel/panico, boca grade/o)
EXP_PANICO = dict(o='anel', pu=.020, b='grade', s=(-.05, -14, -.05, -14))
EXP_CHOQUE = dict(o='anel', pu=.022, b='o', s=(-.04, -12, -.04, -12))
EXP_MALANDRO = dict(c='esperto', b='dentes')

# ------------------------------------------------------------------ Props 2D EM PERSPECTIVA 3/4 DE ALTO ACABAMENTO!
def prop_sapatos_cadarco(c, s, q, mao='D'):
    """par de sapatos de couro pendurados pelos cadarcos com salto, colarinho e brilho"""
    h = s.J[mao]; dx = .12 if mao == 'D' else -.12
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) + .14); c.rotate(8 * math.sin(q * .25))
    # cadarcos ligando a mao aos sapatos
    c.drawLine(0, -.12, -.09, .06, S(.014, '#E8D4B0')); c.drawLine(0, -.12, .10, .10, S(.014, '#E8D4B0'))
    for ox, oy in ((-.10, .08), (.10, .14)):
        sap = cur([(ox - .15, oy + .04), (ox - .13, oy - .08), (ox + .02, oy - .09), (ox + .16, oy - .02), (ox + .15, oy + .06)], True)
        c.drawPath(sap, F('#5A3824', 1, gl((ox - .13, oy - .09), (ox + .15, oy + .06), ['#926040', '#5A3824', '#2C180E'], [0, .5, 1])))
        c.drawPath(sap, S(.024, TR))
        c.drawPath(el(ox - .05, oy - .06, .055, .024), F('#24140C'))  # colarinho interno
        c.drawLine(ox - .14, oy + .055, ox + .14, oy + .055, S(.026, '#22140E'))  # sola
        c.drawLine(ox + .04, oy - .03, ox + .11, oy - .01, S(.014, '#FFFFFF', .45))  # brilho couro
    c.restore()

def prop_coroa_imaginaria(c, s, q):
    """coroa dourada pontilhada flutuando sobre a cabeca em S06 (ironia do 'principe zulu' dentro da igreja!)"""
    c.save(); c.translate(0, -.88 + .04 * math.sin(q * .25))
    cr = pol([(-.30, .10), (-.34, -.14), (-.16, -.02), (0, -.22), (.16, -.02), (.34, -.14), (.30, .10)])
    c.drawPath(cr, F('#FFD84A', .85, gl((-.32, -.22), (.32, .10), ['#FFF4A8', '#F2C030', '#C48A14'], [0, .5, 1])))
    c.drawPath(cr, S(.028, TR))
    for gx in (-.16, 0, .16): c.drawPath(el(gx, .02, .032, .032), F('#E83A32'))
    c.restore()

def prop_carimbo_grande(c, s, q, mao='D'):
    h = s.J[mao]; dx = .14 if mao == 'D' else -.14
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) + .02); c.scale(1.25, 1.25)
    c.drawPath(el(0, -.16, .10, .10), F('#B8783C', 1, gl((-.09, -.24), (.09, -.08), ['#ECA864', '#945622'], None)))
    c.drawPath(el(0, -.16, .10, .10), S(.024, TR))
    c.drawPath(ret(-.18, -.02, .18, .09, .02), F('#7A4A24')); c.drawPath(ret(-.18, -.02, .18, .09, .02), S(.024, TR))
    c.drawPath(ret(-.16, .09, .16, .13, .01), F('#2E9E48'))
    c.restore()

def prop_retrato_3d(c, s, q, mao='D'):
    """moldura barroca 3/4 com espessura lateral, 4 cantoneiras douradas e reflexo de vidro"""
    h = s.J[mao]; dx = .26 if mao == 'D' else -.26
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) - .08); c.scale(1.22, 1.22); c.rotate(4 * math.sin(q * .22))
    # espessura lateral 3/4 a direita
    c.drawPath(pol([(.25, -.30), (.31, -.26), (.31, .34), (.25, .30)]), F('#7A4C0E'))
    c.drawPath(pol([(.25, -.30), (.31, -.26), (.31, .34), (.25, .30)]), S(.022, TR))
    c.drawPath(ret(-.25, -.30, .25, .30, .04), F('#E0AC3A', 1, gl((-.25, -.30), (.25, .30), ['#FFF2A4', '#D89E28', '#8C5C10'], [0, .5, 1])))
    c.drawPath(ret(-.25, -.30, .25, .30, .04), S(.030, TR))
    # 4 cantoneiras douradas
    for sx in (-.21, .21):
        for sy in (-.26, .26): c.drawPath(el(sx, sy, .04, .04), F('#FFF4B2'))
    c.drawPath(ret(-.18, -.23, .18, .23, .02), F('#F2E0B8')); c.drawPath(ret(-.18, -.23, .18, .23, .02), S(.016, '#8C5C10'))
    c.drawPath(el(0, .18, .12, .10), F('#9B2474'))
    c.drawPath(el(0, -.01, .10, .095), F('#FFFFFF')); c.drawPath(el(0, -.01, .10, .095), S(.016, TR))
    for cx, cy in ((-.06, -.10), (0, -.12), (.06, -.10)): c.drawPath(el(cx, cy, .045, .045), F('#D85A24'))
    c.drawPath(el(-.035, -.01, .014, .014), F(TR)); c.drawPath(el(.035, -.01, .014, .014), F(TR))
    c.drawLine(-.05, .04, .05, .04, S(.014, '#B83A14'))
    c.drawLine(-.14, -.16, -.02, -.02, S(.016, '#FFFFFF', .72))
    c.drawLine(-.06, -.18, .02, -.08, S(.010, '#FFFFFF', .55))
    c.restore()

def prop_cedulas_3d(c, s, q, mao='E'):
    """bloco isometrico 3/4 de cedulas com lateral branca listrada + cinta dourada"""
    h = s.J[mao]; dx = -.22 if mao == 'E' else .22
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) - .04); c.scale(1.22, 1.22); c.rotate(-10 + 5 * math.sin(q * .25))
    # face lateral de folhas empilhadas
    c.drawPath(ret(-.22, .06, .22, .16, .01), F('#EFEAD8')); c.drawPath(ret(-.22, .06, .22, .16, .01), S(.022, TR))
    for ly in (.09, .12, .145): c.drawLine(-.20, ly, .20, ly, S(.008, '#9A927E'))
    # face superior verde com medalhao
    c.drawPath(ret(-.22, -.10, .22, .08, .02), F('#56A85E', 1, gl((-.22, -.10), (.22, .08), ['#80D686', '#4A9652', '#286430'], [0, .5, 1])))
    c.drawPath(ret(-.22, -.10, .22, .08, .02), S(.024, TR))
    c.drawPath(el(0, -.01, .065, .05), F('#3B7E42'))
    # cinta dourada envolvendo topo e lateral
    c.drawPath(ret(-.05, -.11, .05, .17, .01), F('#F2C84B')); c.drawPath(ret(-.05, -.11, .05, .17, .01), S(.016, TR))
    c.restore()

def prop_saco_pesado(c, s, q, mao='E'):
    """saco bojudo 3/4 com sombra na base, no de corda duplo, vincos e moedas saindo pela boca"""
    h = s.J[mao]; dx = -.24 if mao == 'E' else .24
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) + .16); c.scale(1.18, 1.18); c.rotate(6 * math.sin(q * .25))
    b = cur([(-.09, -.26), (-.24, -.04), (-.26, .18), (-.12, .28), (.12, .28), (.26, .18), (.24, -.04), (.09, -.26)], True)
    c.drawPath(b, F('#C8965A', 1, gl((-.24, -.24), (.24, .28), ['#F0CC92', '#C8965A', '#7A5028'], [0, .5, 1])))
    c.drawPath(b, S(.030, TR))
    # sombra de peso na base + vincos radiais
    c.drawPath(cur([(-.20, .18), (0, .25), (.20, .18)], False), S(.024, '#6E4622', .55))
    for vx in (-.10, 0, .10): c.drawLine(vx * .5, -.18, vx * 1.4, .06, S(.014, '#7A5028', .6))
    # boca franzida + moedas douradas espiando
    for mx in (-.07, 0, .07): c.drawPath(el(mx, -.30, .05, .035), F('#FFD642')); c.drawPath(el(mx, -.30, .05, .035), S(.014, TR))
    c.drawLine(-.12, -.24, .12, -.24, S(.050, TR)); c.drawLine(-.12, -.24, .12, -.24, S(.028, '#A83228'))
    c.drawPath(el(0, .06, .085, .085), F('#FFD642')); c.drawPath(el(0, .06, .085, .085), S(.018, TR))
    c.restore()

def prop_livro_oco_dinheiro(c, s, q, mao='D'):
    """S16 ('pagar os estudos'): livro grosso aberto/oco com cedulas verdes saltando de dentro!"""
    h = s.J[mao]; dx = .24 if mao == 'D' else -.24
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) - .06); c.scale(1.22, 1.22); c.rotate(-8 + 5 * math.sin(q * .24))
    # capa grossa azul-marinho com lombada dourada
    c.drawPath(ret(-.24, -.20, .24, .20, .03), F('#2A4A7A', 1, gl((-.24, -.20), (.24, .20), ['#4670AE', '#2A4A7A', '#162848'], [0, .5, 1])))
    c.drawPath(ret(-.24, -.20, .24, .20, .03), S(.028, TR))
    c.drawPath(ret(-.22, -.16, -.15, .16, .01), F('#E8BC44'))
    # paginas brancas + leque de notas verdes escapando pelo topo!
    c.drawPath(ret(-.14, -.16, .20, .14, .01), F('#FAF2DE')); c.drawPath(ret(-.14, -.16, .20, .14, .01), S(.016, TR))
    for ox, rot in ((-.08, -16), (.02, 4), (.11, 20)):
        c.save(); c.translate(ox, -.22); c.rotate(rot)
        c.drawPath(ret(-.09, -.07, .09, .07, .01), F('#56A85E')); c.drawPath(ret(-.09, -.07, .09, .07, .01), S(.016, TR))
        c.restore()
    c.restore()

def prop_jornal_grande(c, s, q, mao='D', esc=1.55):
    """jornal dobrado curvado em M suave, 1.55x maior (estilo referencia railroad q31-33!)"""
    h = s.J[mao]; dx = .04 if esc > 1.3 else (.28 if mao == 'D' else -.28)
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) - .10); c.scale(esc, esc); c.rotate(2 * math.sin(q * .18))
    folha = cur([(-.34, -.24), (-.17, -.27), (0, -.23), (.17, -.27), (.34, -.24),
                 (.34, .24), (.17, .21), (0, .25), (-.17, .21), (-.34, .24)], True)
    c.drawPath(folha, F('#F6EFE0', 1, gl((-.34, 0), (.34, 0), ['#FFF8EA', '#DCCCB0', '#FFF8EA'], [0, .5, 1])))
    c.drawPath(folha, S(.026, TR))
    c.drawLine(0, -.23, 0, .24, S(.016, '#8E7E64'))
    c.drawPath(ret(-.28, -.20, -.04, -.15, .01), F('#3A2E2A'))
    c.drawPath(ret(.04, -.20, .28, -.15, .01), F('#3A2E2A'))
    # foto grande do cabelo ruivo cacheado a esquerda
    c.drawPath(ret(-.28, -.12, -.04, .14, .01), F('#E4D2B4')); c.drawPath(ret(-.28, -.12, -.04, .14, .01), S(.014, TR))
    c.drawPath(el(-.16, .03, .072, .068), F('#FFFFFF')); c.drawPath(el(-.16, .03, .072, .068), S(.012, TR))
    for cx, cy in ((-.21, -.04), (-.16, -.06), (-.11, -.04)): c.drawPath(el(cx, cy, .036, .036), F('#D85A24'))
    for ly in (-.10, -.04, .02, .08): c.drawLine(.06, ly, .27, ly, S(.013, '#7E7260'))
    c.drawPath(el(.17, .15, .070, .070), F('#2E9E48')); c.drawPath(el(.17, .15, .070, .070), S(.016, TR))
    c.drawLine(.13, .15, .16, .185, S(.018, '#FFF8D4')); c.drawLine(.16, .185, .21, .115, S(.018, '#FFF8D4'))
    c.restore()

def prop_agua_oxigenada_cobalto(c, s, q, mao='D'):
    """frasco vitoriano AZUL-COBALTO PROFUNDO (alto contraste na parede verde-agua!) com rotulo creme/ouro e rolha!"""
    h = s.J[mao]; dx = .18 if mao == 'D' else -.18
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) - .06); c.scale(1.22, 1.22); c.rotate(-8 + 5 * math.sin(q * .24))
    vidro = cur([(-.14, -.14), (-.07, -.22), (-.06, -.32), (.06, -.32), (.07, -.22), (.14, -.14),
                 (.15, .24), (.11, .28), (-.11, .28), (-.15, .24)], True)
    c.drawPath(vidro, F('#1A48A8', 1, gl((-.15, 0), (.15, 0), ['#5490F0', '#1A48A8', '#0C2464'], [0, .48, 1])))
    c.drawPath(vidro, S(.028, TR))
    # rotulo creme de alto contraste com borda dourada + gota brilhante
    c.drawPath(ret(-.12, -.02, .12, .19, .02), F('#FFF8E6')); c.drawPath(ret(-.12, -.02, .12, .19, .02), S(.016, '#C89232'))
    gota_p = cur([(0, .02), (.055, .11), (0, .16), (-.055, .11)], True)
    c.drawPath(gota_p, F('#38B2F0')); c.drawPath(gota_p, S(.012, '#104488'))
    # rolha de cortica + reflexo especular branco nitido
    c.drawPath(ret(-.055, -.39, .055, -.30, .015), F('#B87A42', 1, gl((-.05, -.39), (.05, -.30), ['#DDA064', '#9E6230'], None)))
    c.drawPath(ret(-.055, -.39, .055, -.30, .015), S(.018, TR))
    c.drawLine(-.10, -.12, -.10, .22, S(.020, '#FFFFFF', .88))
    c.restore()

def prop_mala_3d(c, s, q, mao='D'):
    h = s.J[mao]; dx = .18 if mao == 'D' else -.18
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) + .14); c.scale(1.18, 1.18); c.rotate(8 * math.sin(q * .35))
    c.drawPath(pol([(.25, -.15), (.31, -.11), (.31, .19), (.25, .15)]), F('#4E2810'))
    c.drawPath(ret(-.25, -.15, .25, .15, .03), F('#8E5228', 1, gl((-.25, -.15), (.25, .15), ['#B87442', '#7E4620', '#4E2810'], [0, .5, 1])))
    c.drawPath(ret(-.25, -.15, .25, .15, .03), S(.028, TR))
    c.drawPath(cur([(-.08, -.15), (-.06, -.24), (.06, -.24), (.08, -.15)], False), S(.024, TR))  # alca
    for sx in (-.13, .13): c.drawPath(ret(sx - .025, -.15, sx + .025, .15, .01), F('#E8BE48'))
    c.restore()

def prop_algemas_grossas(c, s, q):
    he, hd = s.J['E'], s.J['D']
    mx, my = (float(he[0]) + float(hd[0])) / 2, (float(he[1]) + float(hd[1])) / 2
    c.save(); c.translate(mx, my); c.scale(1.25, 1.25)
    for ox in (-.12, .12):
        c.drawPath(el(ox, 0, .08, .08), S(.038, TR)); c.drawPath(el(ox, 0, .08, .08), S(.022, '#D8E2EE'))
    c.drawLine(-.05, 0, .05, 0, S(.028, TR)); c.drawLine(-.05, 0, .05, 0, S(.016, '#B0BAC8'))
    c.restore()

def prop_pa_rica(c, s, q, mao='D', ang_base=24, com_lama=False, amp=26):
    h = s.J[mao]; sg = 1 if mao == 'D' else -1
    c.save(); c.translate(float(h[0]) + sg * .10, float(h[1])); c.scale(1.30, 1.30)
    c.rotate(sg * (ang_base + amp * math.sin(q * .50)))
    c.drawLine(0, -.64, 0, .54, S(.042, TR)); c.drawLine(0, -.64, 0, .54, S(.026, '#B8803E'))
    c.drawPath(el(0, -.68, .08, .06), S(.026, TR)); c.drawPath(el(0, -.68, .08, .06), S(.014, '#8A5A28'))
    lam = pol([(-.17, .50), (.17, .50), (.15, .82), (0, .98), (-.15, .82)])
    c.drawPath(lam, F('#A6B2C2', 1, gl((-.16, .50), (.16, .96), ['#DCE4EE', '#96A4B4', '#5A6674'], [0, .5, 1])))
    c.drawPath(lam, S(.028, TR))
    if com_lama:
        c.drawPath(cur([(-.14, .74), (-.06, .62), (.08, .66), (.15, .78), (.04, .92), (-.10, .88)], True), F('#6E4B2E'))
        c.drawPath(el(.04, .98, .035, .045), F('#5A3A20'))  # gota de barro pingando!
    c.restore()

def prop_ficha_vazia(c, s, q, mao='D'):
    """S43 ('ninguem sabe qual era o verdadeiro nome'): ficha de arquivo em branco com silhueta vazia e ?"""
    h = s.J[mao]; dx = .04
    c.save(); c.translate(float(h[0]) + dx, float(h[1]) - .10); c.scale(1.45, 1.45)
    c.drawPath(ret(-.26, -.30, .26, .30, .02), F('#F6EFE0')); c.drawPath(ret(-.26, -.30, .26, .30, .02), S(.026, TR))
    c.drawPath(ret(-.16, -.22, .16, .06, .01), F('#D6CEBE')); c.drawPath(ret(-.16, -.22, .16, .06, .01), S(.016, TR))
    # silhueta cinza vazia + linhas em branco
    c.drawPath(el(0, -.09, .065, .065), F('#8E8678'))
    c.drawPath(el(0, .04, .10, .055), F('#8E8678'))
    for ly in (.14, .21): c.drawLine(-.18, ly, .18, ly, S(.016, '#9C9282'))
    c.restore()

# ------------------------------------------------------------------ ATO 1: S01..S10
@uma
def _S01():
    return Ator('tipotip', [(0, (0, -1.2)), (58, (0, 2.2))], {0: dict(E=(-.42, .75), D=(.42, .75), r=0)},
                [(0, 'esperto'), (30, 'orgulho')], 0, 58, U=.64, sem=1)
def S01(Q, q): pinta(Q, q, [_S01()])

@uma
def _S02():
    return Ator('tipotip', [(46, (0, .85))], {
        46: dict(E=(-.42, .62), D=(.45, .58), ag=.32, fr=16, r=16),
        78: dict(E=(-.48, .35), D=(.52, .22), ag=.08, fr=4, r=10, ramp=5),
    }, [(46, 'foco'), (78, 'esperto')], 46, 106, U=.64, sem=1,
        frente=lambda c, s, q: prop_sapatos_cadarco(c, s, q, 'D') if q >= 68 else None)
def S02(Q, q): pinta(Q, q, [_S02()])

@uma
def _S03():
    return Ator('tipotip', [(94, (0, .45)), (156, (0, 1.05))], {94: dict(E=(-.58, .15), D=(.58, .15), r=0)},
                [(94, 'foco'), (126, 'calmo')], 94, 156, U=.65, sem=1)
def S03(Q, q):
    pinta(Q, q, [_S03()])
    if 120 <= q < 148:
        dt = q - 120; p, _, _ = proj(q, (0, .85, .08))
        Q.estrela(float(p[0]), float(p[1]), 145 * (1 - dt / 28), '#B8EFE0', 1, dt * 8, 6)

@uma
def _S04():
    t = Ator('tipotip', [(144, (0, .95))], {
        144: dict(E=(-.65, -.10), D=(.65, -.10), r=0),
        172: dict(E=(-.82, -.55), D=(.82, -.55), cab=-6, ramp=4),
    }, [(144, 'orgulho'), (172, 'feliz')], 144, 206, U=.65, sem=1)
    f1 = Ator('cidadao1', [(144, (-1.6, 2.2))], {144: dict(E=(-.65, -.30), D=(.65, -.30), r=18)}, [(144, EXP_CHOQUE)], 144, 206, U=.58, sem=2)
    f2 = Ator('cidadao3', [(144, (1.6, 2.2))], {144: dict(E=(-.65, -.30), D=(.65, -.30), r=-18)}, [(144, 'susto')], 144, 206, U=.58, sem=3)
    return t, f1, f2
def S04(Q, q):
    t, f1, f2 = _S04(); pinta(Q, q, [f1, f2, t])

@uma
def _S05():
    # Poses individuais variadas (nada de 4 clones em V!) + expressoes exageradas (sem spam de !)
    a = Ator('cidadao1', [(194, (-1.05, 1.80))], {194: dict(E=(-.32, -.25), D=(.32, -.25), r=14)}, [(194, EXP_CHOQUE)], 194, 262, U=.60, sem=1)
    b = Ator('cidadao2', [(194, (-.35, 1.88))], {194: dict(E=(-.75, -.42), D=(.75, -.42), inc=-5, r=4)}, [(194, 'susto'), (222, EXP_PANICO)], 194, 262, U=.60, sem=2)
    c = Ator('cidadao3', [(194, (.38, 1.88))], {194: dict(E=(-.42, .55), D=(.82, -.15), fr=10, r=-6)}, [(194, 'uau'), (222, EXP_CHOQUE)], 194, 262, U=.60, sem=3)
    d = Ator('cidadao4', [(194, (1.08, 1.80))], {194: dict(E=(-.28, .12), D=(.65, -.40), cab=8, r=-14)}, [(194, 'medo'), (222, 'susto')], 194, 262, U=.60, sem=4)
    return a, b, c, d
def S05(Q, q):
    a, b, c, d = _S05(); pinta(Q, q, [a, b, c, d])

@uma
def _S06():
    # DENTRO da igreja, contra-plongee heroico + coroa imaginaria dourada flutuando sobre ele!
    return Ator('tipotip', [(250, (0, .95))], {
        250: dict(E=(-.24, .18), D=(.76, -.52), r=0),
        294: dict(E=(-.28, .14), D=(.84, -.64), cab=-6, inc=4, ramp=4),
    }, [(250, 'orgulho'), (294, 'fala')], 250, 336, U=.66, sem=1, fala=(265, 332), frente=prop_coroa_imaginaria)
def S06(Q, q): pinta(Q, q, [_S06()])

@uma
def _S07():
    return Ator('tipotip', [(324, (0, .95))], {
        324: dict(E=(-.45, .55), D=(.25, .18), r=-10),
        362: dict(E=(-.65, -.20), D=(.78, -.48), cab=-4, ramp=4),
    }, [(324, 'fala'), (362, 'orgulho')], 324, 398, U=.65, sem=1, fala=(330, 390))
def S07(Q, q): pinta(Q, q, [_S07()])

@uma
def _S08():
    return Ator('tipotip', [(386, (0, .95))], {386: dict(E=(-.50, .45), D=(.62, .68), fr=18, r=12)},
                [(386, 'fala'), (420, 'esperto')], 386, 450, U=.65, sem=1, fala=(398, 446))
def S08(Q, q): pinta(Q, q, [_S08()])

@uma
def _S09():
    a = Ator('cidadao1', [(438, (-1.05, 1.80))], {438: dict(E=(-.52, -.15), D=(.52, -.15), r=12)}, [(438, 'feliz')], 438, 498, U=.60, sem=5)
    b = Ator('cidadao2', [(438, (-.35, 1.88))], {438: dict(E=(-.78, -.52), D=(.78, -.52), pula=.10, r=4)}, [(438, 'uau'), (468, 'feliz')], 438, 498, U=.60, sem=6)
    c = Ator('cidadao3', [(438, (.38, 1.88))], {438: dict(E=(-.35, .20), D=(.72, -.45), r=-6)}, [(438, 'orgulho')], 438, 498, U=.60, sem=7)
    d = Ator('cidadao4', [(438, (1.08, 1.80))], {438: dict(E=(-.62, -.30), D=(.35, .20), r=-12)}, [(438, 'feliz')], 438, 498, U=.60, sem=8)
    return a, b, c, d
def S09(Q, q):
    a, b, c, d = _S09(); pinta(Q, q, [a, b, c, d])

@uma
def _S10():
    # Pastor olhando pro lado (nem le o papel!) enquanto carimba com forca!
    return Ator('pastor', [(486, (0, 1.35))], {
        486: dict(E=(-.45, .55), D=(.62, -.32), r=-10, v=-14),
        514: dict(E=(-.45, .55), D=(.52, .38), fr=14, v=-16, ramp=3),
    }, [(486, 'calmo'), (514, 'sorri')], 486, 548, U=.64, sem=4, frente=lambda c, s, q: prop_carimbo_grande(c, s, q, 'D'))
def S10(Q, q):
    pinta(Q, q, [_S10()])
    if 516 <= q < 544:
        dt = q - 516; p, _, _ = proj(q, (.18, .72, .95))
        Q.estrela(float(p[0]), float(p[1]), 145 * (1 - dt / 28), '#6CE07E', 1, dt * 6, 6)

# ------------------------------------------------------------------ ATO 2: S11..S23
def _multidao_praca(q0, q1, exp):
    pos = [(-2.0, 2.3, 0), (-1.2, 2.8, 0), (1.4, 2.4, 0), (2.2, 2.9, 0), (-2.6, 3.4, 0), (2.6, 3.5, 0)]
    return turma(POVO, pos, q0, q1, exp, sem=8, U=.58, alvo=(0, 1.1, 1.3))

@uma
def _S11():
    return Ator('tipotip', [(536, (-.55, 1.05)), (618, (-.25, 1.05))], {
        536: dict(E=(-.55, .35), D=(.80, -.45), r=12),
        578: dict(E=(-.75, -.45), D=(.85, -.55), cab=-5, ramp=4),
    }, [(536, 'orgulho'), (578, 'feliz')], 536, 618, U=.64, sem=2, fala=(546, 614))
def S11(Q, q): pinta(Q, q, [_S11()])

@uma
def _S12():
    return Ator('tipotip', [(606, (-.48, 1.35))], {
        606: dict(E=(-.42, .65), D=(.82, -.35), r=24),
        640: dict(D=(.88, -.52), r=18, ramp=4),
    }, [(606, 'fala'), (640, 'esperto')], 606, 674, U=.64, sem=2, fala=(615, 668))
def S12(Q, q):
    pinta(Q, q, [_S12()])
    for q0, mx, mz in ((616, .15, 1.75), (632, .42, 1.95), (648, .68, 2.08)):
        if q0 <= q < q0 + 18:
            dt = q - q0; p, _, _ = proj(q, (mx, 2.30, mz))
            Q.estrela(float(p[0]), float(p[1]), 95 * (1 - dt / 18), '#FF5442', 1, dt * 6, 5)

@uma
def _S13():
    return Ator('tipotip', [(662, (-.40, 1.10)), (734, (.40, 1.10))], {
        662: dict(E=(-.25, .18), D=(.82, -.52), r=14),
        698: dict(E=(-.84, -.60), D=(.84, -.60), r=-10, ramp=4),
    }, [(662, 'fala'), (698, 'orgulho')], 662, 734, U=.65, sem=2, fala=(668, 728))
def S13(Q, q): pinta(Q, q, [_S13()])

@uma
def _S14():
    t = Ator('tipotip', [(722, (-.54, 1.15))], {722: dict(E=(-.42, .65), D=(.66, -.18), r=22), 754: dict(D=(.72, -.24), inc=5)},
             [(722, 'esperto'), (754, 'feliz')], 722, 784, U=.64, sem=2, frente=lambda c, s, q: prop_retrato_3d(c, s, q, 'D'))
    c1 = Ator('cidadao1', [(722, (.88, 1.18))], {722: dict(E=(-.58, .08), D=(.42, .65), r=-24)},
              [(722, 'uau'), (754, 'feliz')], 722, 784, U=.62, sem=5, frente=lambda c, s, q: prop_cedulas_3d(c, s, q, 'E'))
    return t, c1
def S14(Q, q):
    t, c1 = _S14(); pinta(Q, q, [t, c1])

@uma
def _S15():
    return Ator('tipotip', [(772, (0, 1.10))], {
        772: dict(E=(-.65, .15), D=(.65, .15), r=0),
        804: dict(E=(-.80, -.35), D=(.80, -.35), inc=4, ramp=4),
    }, [(772, 'esperto'), (804, 'feliz')], 772, 834, U=.64, sem=2,
        frente=lambda c, s, q: (prop_saco_pesado(c, s, q, 'E'), prop_saco_pesado(c, s, q, 'D')))
def S15(Q, q):
    pinta(Q, q, [_S15()])
    moedas(Q, q, 778, (-1.4, 2.0, 1.3), (0, 1.1, 1.35), n=10, dt=4, dur=20, arco=.9, seed=1)
    moedas(Q, q, 784, (1.4, 2.0, 1.3), (0, 1.1, 1.35), n=10, dt=4, dur=20, arco=.9, seed=2)

@uma
def _S16():
    # 'para pagar os estudos': livro grosso oco com notas de dolar saltando + cara de anjinho -> malandro!
    return Ator('tipotip', [(822, (0, 1.15))], {
        822: dict(E=(-.52, .25), D=(.62, .12), r=8),
        856: dict(E=(-.60, -.12), D=(.68, -.20), cab=-5, ramp=4),
    }, [(822, 'feliz'), (856, EXP_MALANDRO)], 822, 890, U=.64, sem=2,
        frente=lambda c, s, q: (prop_livro_oco_dinheiro(c, s, q, 'D'), prop_cedulas_3d(c, s, q, 'E')))
def S16(Q, q): pinta(Q, q, [_S16()])

@uma
def _S17():
    return Ator('tipotip', [(878, (0, 1.10))], {878: dict(E=(-.45, .60), D=(.45, .60), r=0), 910: dict(E=(-.55, .25), D=(.55, .25), cab=8)},
                [(878, 'esperto'), (910, EXP_MALANDRO)], 878, 940, U=.65, sem=2)
def S17(Q, q): pinta(Q, q, [_S17()])

@uma
def _S18():
    return Ator('tipotip', [(928, (0, 1.10))], {928: dict(E=(-.45, .55), D=(.56, -.48), r=0), 966: dict(D=(.60, -.54), cab=-6, inc=4)},
                [(928, 'orgulho'), (966, 'feliz')], 928, 1010, U=.66, sem=2)
def S18(Q, q):
    pinta(Q, q, [_S18()])
    if 960 <= q < 992:
        dt = q - 960; p, _, _ = proj(q, (0, 1.10, 1.88))
        Q.estrela(float(p[0]), float(p[1]), 175 * (1 - dt / 32), '#FF9A3C', 1, dt * 7, 7)

@uma
def _S19():
    return Ator('jornalista', [(998, (0, 1.35))], {
        998: dict(E=(-.45, .45), D=(.55, .35), fr=14, r=0),
        1032: dict(E=(-.65, -.25), D=(.72, -.35), fr=0, cab=-5, ramp=4),
    }, [(998, 'foco'), (1032, 'uau')], 998, 1066, U=.64, sem=5)
def S19(Q, q): pinta(Q, q, [_S19()])

@uma
def _S20():
    # Jornal grande centralizado no peito (estilo railroad q31-33!)
    return Ator('jornalista', [(1054, (0, 1.35))], {
        1054: dict(E=(-.45, .45), D=(.32, -.05), r=4),
        1092: dict(E=(-.45, .45), D=(.30, -.12), inc=3, ramp=4),
    }, [(1054, 'orgulho'), (1092, 'feliz')], 1054, 1128, U=.64, sem=5, frente=lambda c, s, q: prop_jornal_grande(c, s, q, 'D', 1.65))
def S20(Q, q): pinta(Q, q, [_S20()])

@uma
def _S21():
    c1 = Ator('cidadao2', [(1116, (-.62, 1.25))], {1116: dict(D=(.62, -.16), r=18)},
              [(1116, 'uau'), (1160, 'feliz')], 1116, 1202, U=.63, sem=5, frente=lambda c, s, q: prop_jornal_grande(c, s, q, 'D', 1.15))
    c2 = Ator('cidadao3', [(1116, (.78, 1.30))], {1116: dict(E=(-.65, -.25), D=(.65, -.25), r=-20)},
              [(1116, EXP_CHOQUE), (1160, 'orgulho')], 1116, 1202, U=.62, sem=9)
    return c1, c2
def S21(Q, q):
    c1, c2 = _S21(); pinta(Q, q, [c1, c2])

@uma
def _S22():
    t = Ator('tipotip', [(1190, (-.4, 1.10)), (1246, (.3, 1.10))], {1190: dict(E=(-.72, -.42), D=(.72, -.42), r=0)},
             [(1190, 'orgulho'), (1218, 'feliz')], 1190, 1246, U=.65, sem=2)
    return t, _multidao_praca(1190, 1246, [(1190, ['feliz', 'uau'])])
def S22(Q, q):
    t, m = _S22(); pinta(Q, q, m + [t])

@uma
def _S23():
    t = Ator('tipotip', [(1234, (0, 1.10))], {1234: dict(E=(-.84, -.62), D=(.84, -.62), pula=.18, r=0)},
             [(1234, 'feliz'), (1262, EXP_MALANDRO)], 1234, 1288, U=.65, sem=2)
    return t, _multidao_praca(1234, 1288, [(1234, ['feliz', 'uau'])])
def S23(Q, q):
    t, m = _S23(); pinta(Q, q, m + [t])
    moedas(Q, q, 1238, (-1.5, 2.0, 1.4), (0, 1.1, 1.4), n=10, dt=4, dur=18, arco=1.0, seed=3)
    moedas(Q, q, 1244, (1.5, 2.0, 1.4), (0, 1.1, 1.4), n=10, dt=4, dur=18, arco=1.0, seed=4)
    confete(Q, q, 1242, (0, 1.1, 2.3), n=36)

# ------------------------------------------------------------------ ATO 3: S24..S29 (FARMACIA — 3 personagens 100% visiveis!)
@uma
def _S24():
    return Ator('tipotip', [(1276, (-1.2, .85)), (1336, (.65, 1.85))], {
        1276: dict(E=(-.45, .55), D=(.45, .55), fr=14, r=32), 1306: dict(cab=-10, r=18),
    }, [(1276, 'esperto'), (1306, 'foco')], 1276, 1336, U=.64, sem=3)
def S24(Q, q): pinta(Q, q, [_S24()])

@uma
def _S25():
    t = Ator('tipotip', [(1324, (-1.2, 1.00)), (1384, (.05, 1.00))], {1324: dict(E=(-.42, .55), D=(.42, .55), fr=12, r=28)},
             [(1324, 'esperto'), (1356, 'foco')], 1324, 1384, U=.64, sem=3)
    fa = Ator('farmaceutico', [(1324, (.95, 2.10))], {1324: dict(r=-16)}, [(1324, 'calmo')], 1324, 1384, U=.63, sem=6)
    return t, fa
def S25(Q, q):
    t, fa = _S25(); pinta(Q, q, [fa, t])

@uma
def _S26():
    mor = Ator('cidadao2', [(1372, (-1.5, 1.00)), (1408, (-.95, 1.00))], {
        1372: dict(r=38), 1396: dict(E=(-.72, -.38), D=(.72, -.38), inc=-6, ramp=3),
    }, [(1372, 'calmo'), (1396, EXP_CHOQUE)], 1372, 1436, U=.63, sem=7)
    t = Ator('tipotip', [(1372, (.05, 1.00))], {1372: dict(r=-12)}, [(1372, 'foco'), (1412, 'duvida')], 1372, 1436, U=.64, sem=3)
    fa = Ator('farmaceutico', [(1372, (.98, 2.10))], {1372: dict(E=(-.55, .15), r=-18)},
              [(1372, 'calmo')], 1372, 1436, U=.63, sem=6, frente=lambda c, s, q: prop_agua_oxigenada_cobalto(c, s, q, 'E'))
    return mor, t, fa
def S26(Q, q):
    mor, t, fa = _S26(); pinta(Q, q, [fa, t, mor])
    if q >= 1396: exclama(Q, q, (-.95, 1.00, 2.35), 1396, txt='!', cor='#FF5442', esc=1.35)

@uma
def _S27():
    t = Ator('tipotip', [(1424, (.05, 1.05))], {1424: dict(D=(.62, -.15), r=-8), 1456: dict(D=(.68, -.28), cab=-4)},
             [(1424, 'foco'), (1456, EXP_CHOQUE)], 1424, 1488, U=.65, sem=3, frente=lambda c, s, q: prop_agua_oxigenada_cobalto(c, s, q, 'D'))
    fa = Ator('farmaceutico', [(1424, (1.02, 2.10))], {1424: dict(r=-18)}, [(1424, 'neutro')], 1424, 1488, U=.63, sem=6)
    return t, fa
def S27(Q, q):
    t, fa = _S27(); pinta(Q, q, [fa, t])
    if 1452 <= q < 1482:
        dt = q - 1452; p, _, _ = proj(q, (.35, 1.05, 1.42))
        Q.estrela(float(p[0]), float(p[1]), 155 * (1 - dt / 30), '#7AD8FF', 1, dt * 8, 6)

@uma
def _S28():
    # Panico REAL com olhos arregalados (EXP_PANICO) + frasco perto do cabelo ruivo!
    return Ator('tipotip', [(1476, (.05, 1.05))], {
        1476: dict(E=(-.46, -.36), D=(.50, -.42), r=0),
        1504: dict(E=(-.52, -.46), D=(.54, -.48), inc=5, ramp=3),
    }, [(1476, EXP_CHOQUE), (1492, EXP_PANICO)], 1476, 1532, U=.65, sem=3, treme=.04,
        frente=lambda c, s, q: (prop_agua_oxigenada_cobalto(c, s, q, 'D'), suor(c, s, q, 1480, 1532, sg=-1)))
def S28(Q, q): pinta(Q, q, [_S28()])

@uma
def _S29():
    t = Ator('tipotip', [(1520, (.42, 1.05))], {1520: dict(E=(-.62, -.38), D=(.56, -.42), inc=6, r=0)},
             [(1520, EXP_PANICO)], 1520, 1576, U=.65, sem=3, treme=.04,
             frente=lambda c, s, q: (prop_agua_oxigenada_cobalto(c, s, q, 'D'), suor(c, s, q, 1520, 1576, sg=-1)))
    mor = Ator('cidadao2', [(1520, (-.88, 1.05))], {1520: dict(D=(.82, -.18), r=28), 1546: dict(D=(.88, -.26), inc=5)},
               [(1520, 'bravo'), (1546, 'furia')], 1520, 1576, U=.63, sem=7)
    return t, mor
def S29(Q, q):
    t, mor = _S29(); pinta(Q, q, [mor, t])

# ------------------------------------------------------------------ ATO 4: S30..S33 (TREM ANIMADO & JANELA DO VAGAO + PRISAO)
@uma
def _S30():
    t = Ator('tipotip', [(1564, (-1.2, 1.15)), (1624, (1.6, 1.15))], {1564: dict(E=(-.65, -.25), D=(.65, .25), r=75, fr=14)},
             [(1564, EXP_PANICO)], 1564, 1624, U=.64, sem=4, frente=lambda c, s, q: prop_mala_3d(c, s, q, 'D'))
    p1 = Ator('policial1', [(1564, (-2.3, 1.25)), (1624, (.2, 1.25))], {1564: dict(E=(-.60, -.15), D=(.75, -.35), r=75, fr=12)},
              [(1564, 'furia')], 1564, 1624, U=.62, sem=8)
    return t, p1
def S30(Q, q):
    t, p1 = _S30(); pinta(Q, q, [p1, t])
    poeira(Q, q, (-.5, 1.15, .04), 1.0, 1582)

@uma
def _S31():
    # Tip-o-Tip DENTRO DA JANELA do vagao em movimento olhando assustado pra tras (railroad q29-30!)
    return Ator('tipotip', [(1612, (0, 1.15))], {
        1612: dict(E=(-.42, .45), D=(.42, .45), r=-24, cab=6),
        1640: dict(E=(-.52, .25), D=(.52, .25), r=22, cab=-4, ramp=5),
    }, [(1612, 'susto'), (1640, EXP_PANICO)], 1612, 1668, U=.64, sem=4, treme=.02)
def S31(Q, q): pinta(Q, q, [_S31()])

@uma
def _S32():
    t = Ator('tipotip', [(1656, (0, 1.00))], {1656: dict(E=(-.65, -.52), D=(.65, -.52), r=0), 1680: dict(E=(-.72, -.62), D=(.72, -.62), inc=-5)},
             [(1656, EXP_CHOQUE), (1680, EXP_PANICO)], 1656, 1716, U=.64, sem=4, treme=.03)
    p1 = Ator('policial1', [(1656, (-1.6, 1.05)), (1685, (-1.00, 1.02))], {1656: dict(D=(.76, -.18), r=32)}, [(1656, 'ordem'), (1680, 'bravo')], 1656, 1716, U=.62, sem=8)
    p2 = Ator('policial2', [(1656, (1.6, 1.05)), (1685, (1.00, 1.02))], {1656: dict(E=(-.76, -.18), r=-32)}, [(1656, 'ordem'), (1680, 'bravo')], 1656, 1716, U=.62, sem=9)
    return t, p1, p2
def S32(Q, q):
    t, p1, p2 = _S32(); pinta(Q, q, [p1, p2, t])
    if q >= 1680: exclama(Q, q, (0, 1.00, 2.32), 1680, txt='!', cor='#FF5442', esc=1.35)

@uma
def _S33():
    t = Ator('tipotip', [(1704, (-.3, 1.00)), (1778, (.6, 1.00))], {1704: dict(E=(-.16, .40), D=(.16, .40), r=45, cab=14, fr=10)},
             [(1704, 'triste'), (1742, 'cansado')], 1704, 1778, U=.64, sem=4, frente=prop_algemas_grossas)
    p1 = Ator('policial1', [(1704, (-1.15, 1.15)), (1778, (-.25, 1.15))], {1704: dict(D=(.55, .30), r=45)}, [(1704, 'ordem')], 1704, 1778, U=.62, sem=8)
    p2 = Ator('policial2', [(1704, (.55, 1.15)), (1778, (1.45, 1.15))], {1704: dict(E=(-.55, .30), r=45)}, [(1704, 'ordem')], 1704, 1778, U=.62, sem=9)
    return t, p1, p2
def S33(Q, q):
    t, p1, p2 = _S33(); pinta(Q, q, [p1, p2, t])

# ------------------------------------------------------------------ ATO 5: S34..S40 (CELA & TERRENO BALDIO)
@uma
def _S34():
    return Ator('tipotip', [(1766, (0, 1.35))], {1766: dict(cab=14, r=0), 1790: dict(E=(-.55, .25), D=(.55, .25), cab=-6, ramp=4)},
                [(1766, 'triste'), (1790, EXP_MALANDRO)], 1766, 1818, U=.65, sem=5)
def S34(Q, q): pinta(Q, q, [_S34()])

@uma
def _S35():
    t = Ator('tipotip', [(1806, (0, 1.30))], {1806: dict(D=(.68, -.10), r=12), 1842: dict(D=(.76, -.20), fr=10)},
             [(1806, 'esperto'), (1842, EXP_MALANDRO)], 1806, 1872, U=.64, sem=5)
    mor = Ator('cidadao1', [(1806, (1.30, .38)), (1856, (.86, .38))], {1806: dict(r=-35), 1848: dict(fr=12, cab=8)},
               [(1806, 'duvida'), (1848, 'foco')], 1806, 1872, U=.62, sem=8)
    return t, mor
def S35(Q, q):
    t, mor = _S35(); pinta(Q, q, [t, mor])

@uma
def _S36():
    return Ator('tipotip', [(1860, (0, 1.25))], {1860: dict(E=(-.35, .10), D=(.52, -.12), fr=18, r=14), 1894: dict(D=(.58, -.18), fr=20, cab=-6)},
                [(1860, 'esperto'), (1894, 'fala')], 1860, 1920, U=.65, sem=5, fala=(1895, 1920))
def S36(Q, q): pinta(Q, q, [_S36()])

@uma
def _S37():
    t = Ator('tipotip', [(1908, (-.25, 1.30))], {1908: dict(D=(.56, -.14), fr=14, r=12)}, [(1908, EXP_MALANDRO)], 1908, 1966, U=.64, sem=5)
    mor = Ator('cidadao1', [(1908, (.65, .35))], {1908: dict(r=-24), 1926: dict(E=(-.70, -.38), D=(.70, -.38), inc=-5, ramp=3)},
               [(1908, 'foco'), (1926, EXP_CHOQUE)], 1908, 1966, U=.63, sem=8)
    return t, mor
def S37(Q, q):
    t, mor = _S37(); pinta(Q, q, [t, mor])

@uma
def _S38():
    c1 = Ator('cidadao1', [(1954, (-2.8, 1.4)), (2022, (-1.2, 1.4))], {1954: dict(D=(.72, -.35), r=55, fr=16)}, [(1954, 'ordem')], 1954, 2022, U=.62, sem=1, frente=lambda c, s, q: prop_pa_rica(c, s, q, 'D'))
    c2 = Ator('cidadao2', [(1954, (-1.2, 1.2)), (2022, (.2, 1.2))], {1954: dict(D=(.72, -.35), r=45, fr=16)}, [(1954, 'uau')], 1954, 2022, U=.63, sem=2, frente=lambda c, s, q: prop_pa_rica(c, s, q, 'D'))
    c3 = Ator('cidadao3', [(1954, (.4, 1.6)), (2022, (1.5, 1.6))], {1954: dict(E=(-.72, -.35), r=40, fr=16)}, [(1954, 'furia')], 1954, 2022, U=.61, sem=3, frente=lambda c, s, q: prop_pa_rica(c, s, q, 'E'))
    pos_f = [(-2.3, 2.7, 0), (-.5, 2.8, 0), (.9, 3.0, 0), (2.3, 2.8, 0)]
    return c1, c2, c3, turma(POVO, pos_f, 1954, 2022, [(1954, ['ordem', 'uau'])], sem=6, U=.58, alvo=(0, 1.5, .8))
def S38(Q, q):
    c1, c2, c3, f = _S38(); pinta(Q, q, f + [c1, c2, c3])
    poeira(Q, q, (-1.4, 1.4, .04), 1.0, 1978)

@uma
def _S39():
    # Afastados dos buracos (y=1.15..1.45, buracos em y>=2.30) + corpos inclinados cavando furiosamente!
    c1 = Ator('cidadao1', [(2010, (-1.25, 1.35))], {2010: dict(E=(-.45, .35), D=(.58, .25), fr=26, ag=.20, r=20)}, [(2010, 'foco'), (2048, 'ordem')], 2010, 2086, U=.63, sem=1, frente=lambda c, s, q: prop_pa_rica(c, s, q, 'D', 42, True, 32))
    c2 = Ator('cidadao2', [(2010, (.10, 1.15))], {2010: dict(E=(-.45, .35), D=(.58, .25), fr=28, ag=.22, r=-12)}, [(2010, 'furia')], 2010, 2086, U=.64, sem=2, frente=lambda c, s, q: prop_pa_rica(c, s, q, 'D', 46, True, 34))
    c3 = Ator('cidadao3', [(2010, (1.35, 1.45))], {2010: dict(E=(-.58, .25), D=(.45, .35), fr=26, ag=.20, r=-22)}, [(2010, 'ordem')], 2010, 2086, U=.62, sem=3, frente=lambda c, s, q: prop_pa_rica(c, s, q, 'E', 42, True, 32))
    return c1, c2, c3
def S39(Q, q):
    c1, c2, c3 = _S39(); pinta(Q, q, [c1, c2, c3])
    poeira(Q, q, (.1, 1.25, .04), .95, 2024)
    poeira(Q, q, (-1.25, 1.4, .04), .90, 2054)

@uma
def _S40():
    # c1 ergue a pa com torrao de barro pingando pra camera!
    c1 = Ator('cidadao1', [(2074, (-.78, 1.25))], {2074: dict(E=(-.42, .80), D=(.62, -.15), cab=12, r=14)},
              [(2074, 'cansado'), (2105, 'triste')], 2074, 2140, U=.63, sem=1, frente=lambda c, s, q: prop_pa_rica(c, s, q, 'D', -10, True, 4))
    c2 = Ator('cidadao2', [(2074, (.76, 1.25))], {2074: dict(E=(-.55, .25), D=(.55, .25), cab=14, fr=12, r=-14)},
              [(2074, 'confuso'), (2105, 'triste')], 2074, 2140, U=.63, sem=2)
    return c1, c2
def S40(Q, q):
    c1, c2 = _S40(); pinta(Q, q, [c1, c2])

# ------------------------------------------------------------------ ATO 6: S41..S44 (4 PLANOS DISTINTOS — ZERO REPETICAO!)
@uma
def _S41():
    return Ator('tipotip', [(2128, (0, .80)), (2192, (0, 1.55))], {
        2128: dict(r=135, cab=-6), 2162: dict(r=180, cab=0, ramp=6),
    }, [(2128, EXP_MALANDRO), (2162, 'calmo')], 2128, 2192, U=.64, sem=6)
def S41(Q, q): pinta(Q, q, [_S41()])

@uma
def _S42():
    return Ator('tipotip', [(2180, (0, 1.55)), (2258, (0, 6.20))], {2180: dict(r=180)}, [(2180, 'calmo')], 2180, 2258, U=.64, sem=6)
def S42(Q, q): pinta(Q, q, [_S42()])

@uma
def _S43():
    # Policial na delegacia/arquivo segurando ficha em branco com ? ("Ate hoje, ninguem sabe sequer...")
    return Ator('policial1', [(2246, (0, 1.35))], {
        2246: dict(E=(-.45, -.35), D=(.28, -.05), cab=8, r=4),
        2286: dict(E=(-.52, -.42), D=(.26, -.08), cab=-6, ramp=5),
    }, [(2246, 'duvida'), (2286, 'confuso')], 2246, 2324, U=.64, sem=8, frente=lambda c, s, q: prop_ficha_vazia(c, s, q, 'D'))
def S43(Q, q):
    pinta(Q, q, [_S43()])
    if q >= 2272: exclama(Q, q, (0, 1.35, 2.32), 2272, txt='?', cor='#FFE04A', esc=1.35)

def S44(Q, q):
    # Estrada 100% VAZIA ao por do sol (so poeira sumindo no horizonte!)
    poeira(Q, q, (0, 5.5, .08), 1.4, 2320)
