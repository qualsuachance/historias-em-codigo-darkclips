# som/cena.py : v2 — SFX naturais, discretos e organicos (sem bips/pops artificiais!) + musica de fundo mais baixa e limpa.
from sons import *

PANCADAS = (
    (166, 4, .30),
    (516, 4, .28),
    (1396, 5, .35),
    (1680, 5, .36),
)
CAM = -16

def efeitos(X):
    # ambientes bem sutis e naturais por locacao
    X.amb(norm(vento(18.5, 1)), 0, 550, -37)
    X.amb(norm(vento(25.5, 2)), 538, 1290, -34)
    X.amb(norm(vento(10.5, 3)), 1278, 1578, -38)
    X.amb(norm(vento(7.5, 4)), 1566, 1782, -32)
    X.amb(norm(vento(6.5, 5)), 1770, 1966, -38)
    X.amb(norm(vento(15.5, 6)), 1954, 2413, -33)

    # ATO 1: passos suaves na igreja, madeira/carimbo discreto (sem pops sinteticos!)
    for q in range(12, 54, 14): X(passo(1), q, -23, 0)
    X(passo(2), 126, -22, 0)
    X(passo(1), 166, -21, 0)
    X(madeira(160, 1), 516, -21, .05)    # batida seca do carimbo na mesa

    # ATO 2: palco, aplausos e moedas bem discretas (naturais, nao metalicas estridentes)
    X(aplauso(1.8, 1), 460, -24)
    X(madeira(180, 2), 750, -23, .08)
    X(tinido(1150, 4), 795, -24, -.08)
    X(tinido(1250, 5), 815, -25, .08)
    X(aplauso(2.2, 2), 1196, -23)
    X(viva(1.8, 1), 1238, -24)

    # ATO 3: farmacia — porta de madeira + batida sutil no flagra
    X(madeira(170, 3), 1284, -22)
    X(baque(.32, 62, 3), 1396, -19, -.1)
    X(tinido(1050, 7), 1456, -24, .08)

    # ATO 4: trem a vapor natural + passos correndo + prisao
    X(vapor(2.4, 1), 1572, -20, .15)
    for q in range(1576, 1622, 11): X(passo(2), q, -22, -.1)
    X(vapor(2.0, 2), 1620, -22, 0)
    X(baque(.34, 58, 4), 1680, -18)

    # ATO 5: grade metalica / madeira na cela + pas cavando terra
    X(madeira(150, 4), 1772, -22)
    for q in range(1975, 2075, 18): X(passo(1), q, -22, -.08)

    # ATO 6: passos saindo da cadeia sumindo na estrada
    for q in range(2140, 2235, 18): X(passo(1), q, -24, 0)

def musica(Mu):
    m = Mu(15, 6)  # 120 BPM — trilha ~5 dB mais baixa para a voz dominar com naturalidade
    t = m.toca
    prog_curiosa = ['D3 F4 A4 D5', 'A2 E4 A4 C#5', 'Bb2 D4 F4 Bb4', 'A2 E4 G4 A4']
    prog_golpe   = ['G2 Bb3 D4 G4', 'D3 F4 A4 D5', 'Eb3 G4 Bb4 Eb5', 'D3 F#4 A4 D5']
    prog_tensa   = ['D3 F4 A4 D5', 'C3 E4 G4 C5', 'Bb2 D4 F4 Bb4', 'A2 E4 G#4 A4']
    prog_mist    = ['D3 F4 A4 D5', 'Bb2 D4 F4 A4', 'G2 Bb3 D4 G4', 'A2 E4 A4 C#5']

    for i in range(162):
        if i in (92, 126):
            continue
        if i < 36:
            c = prog_curiosa[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .6, .75, g=-19)
            m.ac('dedo', pizz, i + .5, c.split()[1:], .26, .65, g=-23, pan=.18)
            if i % 2 == 0: t('perc', bumbo, i, None, None, .50, g=-23)
        elif i < 86:
            c = prog_golpe[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .68, .80, g=-18)
            m.ac('dedo', pizz, i + .5, c.split()[1:], .28, .70, g=-22, pan=-.15)
            if i % 2 == 0: t('perc', bumbo, i, None, None, .55, g=-22)
        elif i < 118:
            c = prog_tensa[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .75, .85, g=-17)
            m.ac('cordas', arco, i, c.split()[1:], .85, .55, g=-23, pan=.12)
            if i % 2 == 0: t('perc', timpano, i, 'D2' if i % 4 == 0 else 'A1', .4, .70, g=-21)
        elif i < 142:
            c = prog_golpe[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .68, .78, g=-18)
            m.ac('dedo', pizz, i + .5, c.split()[1:], .28, .68, g=-22, pan=.18)
            if i % 2 == 0: t('perc', bumbo, i, None, None, .52, g=-22)
        else:
            c = prog_mist[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .85, .65, g=-20)
            if i % 2 == 0:
                m.ac('cordas', arco, i, c.split()[1:], 1.2, .48, g=-24, pan=-.1)

    m.mel('sopro', fagote, 2, 'D4:1 F4:.5 A4:.5 G4:1 F4:.5 E4:.5 D4:1.5 A3:.5 D4:2', oit=0, g=-24, pan=-.15, rev=-10)
    m.mel('sopro', celesta, 146, 'D5:1 A4:1 F4:1 E4:1 D4:3', oit=0, g=-23, pan=0, rev=-8)
    return m
