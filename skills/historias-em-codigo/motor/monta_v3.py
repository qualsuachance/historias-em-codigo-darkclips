# monta_v3.py : montador com transicoes diversificadas (passa 3D, zoom_in, whip_pan com motion blur, corte seco) + legendas + grao + audio.
import argparse, os, sys, subprocess, math, numpy as np, cv2
from concurrent.futures import ProcessPoolExecutor

SKILL_MOTOR = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [SKILL_MOTOR]

p = argparse.ArgumentParser()
p.add_argument('hist')
p.add_argument('K')
p.add_argument('saida')
p.add_argument('--esc', type=float, default=.5)
p.add_argument('--crf', type=int, default=16)
p.add_argument('--grao', type=float, default=1.5)
p.add_argument('--previa', action='store_true', help='Sai na resolucao de trabalho (540x960), sem upscale p/ 1080x1920')
A = p.parse_args()

H = os.path.abspath(A.hist)
sys.path[:0] = [H]
import legendas, plano

W_, H_ = int(round(1080 * A.esc)), int(round(1920 * A.esc))
N = plano.NQ
LEG = [(int(a), int(b), t) for a, b, t in (l.rstrip('\n').split('\t') for l in open(H + '/som/legendas.tsv', encoding='utf-8') if l.strip())]
_L = {}
PAS = SKILL_MOTOR + '/passa'
EM = getattr(plano, 'EMENDAS', [])

def le(c, q):
    fa = plano.CLIPES[c]['q']
    qq = min(max(q, fa[0]), fa[1])
    a = cv2.imread(f'{A.K}/{c}/q{qq:04d}.jpg')
    assert a is not None, (c, qq)
    return (a if a.shape[1] == W_ else cv2.resize(a, (W_, H_))).astype(np.float32)

def objeto(ob, dr, t):
    a = cv2.imread(f'{PAS}/{ob}_{"h" if dr[0] else "v"}/p{t + 8:02d}.webp', -1)
    assert a is not None, (ob, dr, t)
    a = a.astype(np.float32); a[..., :3] *= a[..., 3:] / 255
    r = 5.5; n = 13; y, x = np.mgrid[:n, :n] - n // 2
    k = np.clip(r + .5 - np.hypot(x, y), 0, 1).astype(np.float32)
    a = cv2.filter2D(a, -1, k / k.sum(), borderType=cv2.BORDER_REPLICATE)
    if dr[0] < 0: a = a[:, ::-1]
    if dr[1] < 0: a = a[::-1]
    return cv2.resize(a, (W_, H_), interpolation=cv2.INTER_CUBIC).clip(0, 255)

def passa(q, e):
    de, para, qe, dr, ob = e[:5]; t = q - qe; o = objeto(ob, dr, t); al = o[..., 3] / 255
    u = (-118. if dr[0] else 208.) * t * (dr[0] or dr[1]) * A.esc
    eixo = 1 if dr[0] else 0; n = al.shape[eixo]; c = n / 2 + u
    M = al if eixo == 1 else al.T; X = np.arange(n, dtype=np.float32)
    tem = M > .55
    p0 = np.where(tem.any(1), tem.argmax(1), c)
    p1 = np.where(tem.any(1), n - 1 - tem[:, ::-1].argmax(1), c)
    b = (p0 + p1) / 2
    b = np.where(p0 <= 1, np.minimum(b, c), b)
    b = np.where(p1 >= n - 2, np.maximum(b, c), b)
    b = cv2.GaussianBlur(b.astype(np.float32).reshape(-1, 1), (1, 31), 0).ravel()
    lado = (dr[0] > 0) if eixo == 1 else (dr[1] < 0)
    m = (X[None] > b[:, None]) if lado else (X[None] < b[:, None])
    m = m if eixo == 1 else m.T
    if m.all(): f = le(para, q)
    elif not m.any(): f = le(de, q)
    else: f = np.where(m[..., None], le(para, q), le(de, q))
    return f * (1 - al[..., None]) + o[..., :3]

def _zoom_img(img, z):
    if abs(z - 1.0) < 1e-4: return img
    M = cv2.getRotationMatrix2D((W_ / 2, H_ / 2), 0, z)
    return cv2.warpAffine(img, M, (W_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)

def zoom_in(q, e):
    de, para, qe = e[0], e[1], e[2]
    u = max(0.0, min(1.0, (q - (qe - 3)) / 6.0))
    if u < 0.5:
        t = (u * 2) ** 2
        f = _zoom_img(le(de, q), 1.0 + 0.28 * t)
        return cv2.GaussianBlur(f, (0, 0), 1.2 + 3.5 * t)
    t = 1.0 - ((u - 0.5) * 2); t = t * t
    f = _zoom_img(le(para, q), 1.0 + 0.16 * t)
    return cv2.GaussianBlur(f, (0, 0), 0.5 + 2.2 * t)

def whip_pan(q, e):
    de, para, qe, dr = e[0], e[1], e[2], e[3]
    sg = 1 if dr[0] >= 0 else -1
    u = max(0.0, min(1.0, (q - (qe - 3)) / 6.0))
    s = u * u * (3 - 2 * u)
    fa = le(de, q); fb = le(para, q)
    dx = int(round(s * W_))
    out = np.zeros_like(fa)
    if sg > 0:
        if W_ - dx > 0: out[:, :W_ - dx] = fa[:, dx:]
        if dx > 0: out[:, W_ - dx:] = fb[:, :dx]
    else:
        if W_ - dx > 0: out[:, dx:] = fa[:, :W_ - dx]
        if dx > 0: out[:, :dx] = fb[:, W_ - dx:]
    vel = math.sin(u * math.pi)
    k = max(3, int(round(vel * 34 * A.esc)) | 1)
    ker = np.zeros((1, k), np.float32); ker[0, :] = 1.0 / k
    return cv2.filter2D(out, -1, ker, borderType=cv2.BORDER_REPLICATE)

def quadro(q):
    a = None
    for e in EM:
        tp = e[4]
        if tp == 'corte':
            continue
        elif tp == 'zoom_in' and (e[2] - 3 <= q <= e[2] + 2):
            a = zoom_in(q, e)
        elif tp == 'whip_pan' and (e[2] - 3 <= q <= e[2] + 2):
            a = whip_pan(q, e)
        elif tp not in ('corte', 'zoom_in', 'whip_pan') and abs(q - e[2]) <= 8:
            a = passa(q, e)
    if a is None:
        c = EM[0][0]
        for e in EM:
            if q >= e[2]: c = e[1]
        a = le(c, q)

    g = np.random.default_rng(q)
    a += (cv2.resize(g.normal(0, 1, (H_ // 2 + 1, W_ // 2 + 1)).astype(np.float32), (W_, H_)) * .7 +
          g.normal(0, 1, (H_, W_)).astype(np.float32) * .5)[..., None] * A.grao
    x = next((x for x in LEG if x[0] <= q < x[1]), None)
    if x:
        t = q - x[0]
        k = round((1 - .16 * math.exp(-t * .55) * math.cos(t * 1.05)), 3) if t < 9 else 1.
        ch = (x[2], k)
        if ch not in _L: _L[ch] = legendas.desenha(x[2], A.esc * k)
        X, Y, rgb, al = _L[ch]
        X = int(round(540 * A.esc - al.shape[1] / 2))
        Y = int(round(1376 * A.esc - 88 * A.esc * k + (1 - k) * -20 * A.esc))
        h, w = al.shape[:2]
        r = a[Y:Y + h, max(X, 0):X + w]
        z = max(-X, 0)
        al = al[:, z:z + r.shape[1]]
        r[:] = r * (1 - al) + rgb[:, z:z + r.shape[1], ::-1] * 255 * al
    return np.clip(a + .5, 0, 255).astype(np.uint8).tobytes()

if __name__ == '__main__':
    som = ['-i', H + '/som/mix.wav']
    vf = 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.65:5:5:0.0,scale=out_color_matrix=bt709:out_range=tv' if (W_ < 1080 and not A.previa) else 'scale=out_color_matrix=bt709:out_range=tv'
    c = ['ffmpeg', '-y', '-loglevel', 'error', '-threads', '0', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
         '-s', f'{W_}x{H_}', '-r', '30', '-i', '-'] + som + [
         '-c:v', 'libx264', '-preset', 'medium', '-crf', str(A.crf), '-pix_fmt', 'yuv420p',
         '-vf', vf, '-colorspace', 'bt709',
         '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart',
         '-c:a', 'aac', '-b:a', '256k', '-shortest', A.saida]
    f = subprocess.Popen(c, stdin=subprocess.PIPE)
    with ProcessPoolExecutor(os.cpu_count() or 8) as ex:
        for b in ex.map(quadro, range(N), chunksize=6):
            f.stdin.write(b)
    f.stdin.close()
    sys.exit(f.wait())
