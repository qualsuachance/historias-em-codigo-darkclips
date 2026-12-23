# gera_mapa.py : pinta um mapa estilizado vintage da Africa com a Etiopia iluminada para usar no quadro 3D de E1/E2.
import math, os, random, skia, numpy as np

W, H = 1024, 1024
surf = skia.Surface(W, H)
c = surf.getCanvas()

TR = '#3A2B33'
def hx(h, a=1.0):
    h = h.lstrip('#')
    return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(255 * max(0, min(1, a)))))
def F(col, a=1.0, sh=None):
    p = skia.Paint(AntiAlias=True, Color=hx(col, a))
    if sh: p.setShader(sh)
    return p
def S(w, col=TR, a=1.0):
    return skia.Paint(AntiAlias=True, Color=hx(col, a), Style=skia.Paint.kStroke_Style,
                      StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
def gl(a, b, cs, ps=None):
    return skia.GradientShader.MakeLinear([skia.Point(*a), skia.Point(*b)], [hx(k) for k in cs], ps)
def cur(P, fecha=True, t=.45):
    P = [np.array(q, float) for q in P]; n = len(P); p = skia.Path(); p.moveTo(*P[0])
    for i in range(n if fecha else n - 1):
        a = P[(i - 1) % n] if (fecha or i > 0) else P[0]
        b = P[i]; cc = P[(i + 1) % n]; d = P[(i + 2) % n] if (fecha or i < n - 2) else P[-1]
        p.cubicTo(*(b + (cc - a) * t / 3), *(cc - (d - b) * t / 3), *cc)
    if fecha: p.close()
    return p

# 1) Fundo oceano/pergaminho aquarelado quente combinando com o estilo da animacao
c.drawRect(skia.Rect.MakeWH(W, H), F('#B8D8DC', 1, gl((0, 0), (W, H), ['#CFE6E2', '#A8CFD4', '#8ABCC4'], [0, .55, 1])))

# Grades nauticas sutis de mapa antigo
for x in range(128, W, 128):
    c.drawLine(x, 40, x, H - 40, S(2.0, '#5A7E86', .28))
for y in range(128, H, 128):
    c.drawLine(40, y, W - 40, y, S(2.0, '#5A7E86', .28))

# Moldura interna de pergaminho desenhado
c.drawRect(skia.Rect.MakeLTRB(34, 34, W - 34, H - 34), S(6, '#6E5840', .55))
c.drawRect(skia.Rect.MakeLTRB(48, 48, W - 48, H - 48), S(2.5, '#6E5840', .45))

# 2) Silhueta geografica bem desenhada do continente africano + Madagascar
africa_pts = [
    (360, 140), (430, 130), (505, 150), (555, 185), (625, 190), (675, 198),
    (705, 255), (745, 340), (775, 395), (848, 420), (835, 485), (775, 550),
    (755, 625), (740, 695), (695, 765), (645, 835), (585, 885), (535, 892),
    (495, 835), (470, 745), (450, 650), (435, 565), (415, 510), (355, 495),
    (280, 490), (220, 460), (180, 395), (175, 325), (210, 265), (255, 215), (305, 165)
]
africa = cur(africa_pts, True)

# Sombra suave do continente no oceano
c.save(); c.translate(10, 12)
sh = F('#385662', .32); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
c.drawPath(africa, sh)
c.restore()

# Preenchimento do continente (tom pergaminho/sepia colonial neutro)
c.drawPath(africa, F('#D4C3A3', 1, gl((180, 140), (780, 880), ['#E2D4B8', '#CBB896', '#B5A07E'], [0, .5, 1])))
# Linhas sutis de divisoes coloniais antigas (apenas textura visual, sem texto!)
c.save(); c.clipPath(africa, doAntiAlias=True)
for a, b in [((220, 350), (760, 350)), ((360, 140), (380, 500)), ((530, 170), (520, 650)),
             ((460, 620), (750, 620)), ((490, 740), (710, 740)), ((620, 350), (650, 620))]:
    c.drawLine(a[0], a[1], b[0], b[1], S(3, '#8C7A5E', .38))
c.restore()
c.drawPath(africa, S(7.5, TR))

# Madagascar
mad = cur([(795, 675), (825, 665), (842, 720), (825, 790), (792, 785), (782, 730)], True)
c.drawPath(mad, F('#CEBD9C')); c.drawPath(mad, S(6, TR))

# 3) ETIOPIA em destaque brilhante no Chifre da Africa (verde, amarelo, vermelho + brilho dourado)
et_pts = [(690, 372), (735, 352), (795, 398), (805, 442), (760, 472), (702, 466), (675, 420)]
et = cur(et_pts, True)
# Halo dourado luminoso ao redor da Etiopia
halo = F('#FFE266', .65); halo.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
c.drawPath(et, halo)
# Preenchimento nas cores imperiais da Etiopia (suave, artistico)
c.drawPath(et, F('#F2C53D', 1, gl((740, 355), (740, 470), ['#349C4C', '#F5CA3E', '#DF3832'], [0, .5, 1])))
c.drawPath(et, S(7.5, '#FFF8D4'))
c.drawPath(et, S(4.5, TR))

# Pequena estrela dourada no centro da Etiopia
sx, sy = 742, 416
st = []
for i in range(10):
    ang = -math.pi / 2 + i * math.pi / 5
    rr = 20 if i % 2 == 0 else 8
    st.append((sx + rr * math.cos(ang), sy + rr * math.sin(ang)))
p_st = skia.Path(); p_st.moveTo(*st[0]); [p_st.lineTo(*q) for q in st[1:]]; p_st.close()
c.drawPath(p_st, F('#FFF6C2')); c.drawPath(p_st, S(2.5, TR))

# 4) Rosa-dos-ventos estilizada no canto inferior esquerdo (toque de mapa historico)
rx, ry = 215, 795
c.drawCircle(rx, ry, 62, S(3.5, '#5E4B38', .65))
c.drawCircle(rx, ry, 52, S(2.0, '#5E4B38', .45))
for i in range(8):
    ang = i * math.pi / 4
    L = 56 if i % 2 == 0 else 36
    w = 10 if i % 2 == 0 else 6
    px, py = rx + L * math.cos(ang), ry + L * math.sin(ang)
    nx, ny = -math.sin(ang) * w, math.cos(ang) * w
    pt = skia.Path(); pt.moveTo(rx, ry); pt.lineTo(rx + nx, ry + ny); pt.lineTo(px, py); pt.lineTo(rx - nx, ry - ny); pt.close()
    c.drawPath(pt, F('#C83E34' if i == 6 else '#5E4B38', .85))

# Vinheta suave nas bordas do pergaminho
vig = skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), W * .72, [hx('#000000', 0), hx('#5A4024', .22)], [.62, 1.0])
c.drawRect(skia.Rect.MakeWH(W, H), F('#FFFFFF', 1, vig))

out_dir = r'C:\Users\Kayk\.gemini\antigravity\scratch\tratado-wuchale\tex'
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, 'mapa_africa.png')
surf.makeImageSnapshot().save(out_path, skia.kPNG)
print('Salvo:', out_path)
