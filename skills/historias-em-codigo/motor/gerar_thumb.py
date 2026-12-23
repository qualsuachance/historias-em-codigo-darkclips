#!/usr/bin/env python3
"""gerar_thumb.py : gera thumbnail padronizada 1080x1920 (9:16) para Shorts/Reels/TikTok.

Uso:
  python gerar_thumb.py <frame.jpg|video.mp4> <saida_thumb.png> --linha1 "1 PALAVRA ERRADA" --linha2 "VIROU GUERRA!" [--tempo 21.8]
"""
import argparse, os, subprocess, sys, tempfile
import cv2, numpy as np, skia

MOTOR = os.path.dirname(os.path.abspath(__file__))
if MOTOR not in sys.path:
    sys.path.insert(0, MOTOR)
import fontes

W, H = 1080, 1920

def hx(h, a=1.0):
    h = h.lstrip('#')
    return skia.Color(int(h[:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(255 * max(0.0, min(1.0, a)))))

def extrai_frame(src, tempo=None):
    ext = os.path.splitext(src)[1].lower()
    if ext in ('.mp4', '.mov', '.mkv', '.webm'):
        tmp = os.path.join(tempfile.mkdtemp(), 'frame.png')
        cmd = ['ffmpeg', '-y', '-loglevel', 'error']
        if tempo is not None:
            cmd += ['-ss', str(tempo)]
        cmd += ['-i', src, '-frames:v', '1', tmp]
        subprocess.run(cmd, check=True)
        img = cv2.imread(tmp)
    else:
        img = cv2.imread(src)
    assert img is not None, f'Nao foi possivel ler {src}'
    return img

def realca_foto(bgr):
    img = cv2.resize(bgr, (W, H), interpolation=cv2.INTER_CUBIC)
    # Leve contraste + saturacao + nitidez para brilhar no feed pequeno do celular
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.15, 0, 255)
    hsv[..., 2] = np.clip(hsv[..., 2] * 1.04, 0, 255)
    img = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    blur = cv2.GaussianBlur(img, (0, 0), 2.0)
    img = cv2.addWeighted(img, 1.25, blur, -0.25, 0)
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGBA)

def desenha_texto(c, txt, y, tf, tam_max, cores, borda='#140D18'):
    txt = txt.upper()
    ft = skia.Font(tf, tam_max)
    w = ft.measureText(txt)
    if w > 960:
        tam_max = tam_max * (960.0 / w)
        ft = skia.Font(tf, tam_max)
        w = ft.measureText(txt)
    x = (W - w) / 2.0
    blob = skia.TextBlob.MakeFromString(txt, ft)

    # Sombra projetada forte para leitura em miniatura
    sh = skia.Paint(AntiAlias=True, Color=hx('#0A060E', .85))
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawTextBlob(blob, x, y + 12, sh)

    # Contorno grosso escuro
    st = skia.Paint(AntiAlias=True, Color=hx(borda), Style=skia.Paint.kStroke_Style,
                    StrokeWidth=tam_max * .18, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    c.drawTextBlob(blob, x, y, st)

    # Preenchimento (solido ou degrade vertical vibrante)
    if isinstance(cores, (list, tuple)):
        grad = skia.GradientShader.MakeLinear([skia.Point(0, y - tam_max * .85), skia.Point(0, y + 10)],
                                              [hx(k) for k in cores])
        fl = skia.Paint(AntiAlias=True, Shader=grad)
    else:
        fl = skia.Paint(AntiAlias=True, Color=hx(cores))
    c.drawTextBlob(blob, x, y, fl)
    return tam_max

def gerar(src, saida, linha1, linha2='', tempo=None):
    rgba = realca_foto(extrai_frame(src, tempo))
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.drawImage(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType), 0, 0)

    # Degrade escuro sutil no topo e rodape para destacar a headline sem escurecer o personagem no centro
    top_g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 620)], [hx('#0E0814', .76), hx('#0E0814', 0)])
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 620), skia.Paint(Shader=top_g))
    bot_g = skia.GradientShader.MakeLinear([skia.Point(0, H - 360), skia.Point(0, H)], [hx('#0E0814', 0), hx('#0E0814', .52)])
    c.drawRect(skia.Rect.MakeLTRB(0, H - 360, W, H), skia.Paint(Shader=bot_g))

    tf = fontes.skia_letreiro()
    desenha_texto(c, linha1, 235, tf, 114, '#FFFFFF')
    if linha2:
        desenha_texto(c, linha2, 375, tf, 138, ['#FFF275', '#FFC824', '#FF7A18'])

    os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    surf.makeImageSnapshot().save(saida, skia.kPNG)
    print('Thumbnail salva:', saida)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('src', help='Frame (.jpg/.png) ou video (.mp4)')
    p.add_argument('saida', help='Caminho de saida (.png)')
    p.add_argument('--linha1', required=True, help='Linha 1 da headline (branca)')
    p.add_argument('--linha2', default='', help='Linha 2 da headline (amarelo/laranja)')
    p.add_argument('--tempo', type=float, default=None, help='Segundo do video (se src for .mp4)')
    a = p.parse_args()
    gerar(a.src, a.saida, a.linha1, a.linha2, a.tempo)
