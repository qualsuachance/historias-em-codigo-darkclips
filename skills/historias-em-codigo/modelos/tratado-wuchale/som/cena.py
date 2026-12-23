# som/cena.py : musica e efeitos de O Tratado de Wuchale (1889).
from sons import *

PANCADAS = (
    (70, 5, .45),
    (447, 5, .45),
    (651, 6, .50),
    (700, 6, .55),
    (855, 5, .50),
    (1013, 4, .45),
)
CAM = -12

def efeitos(X):
    # ambientes por cena
    X.amb(norm(vento(5.0, 1)), 0, 136, -27)
    X.amb(norm(vento(14.0, 2)), 126, 534, -33)
    X.amb(norm(vento(8.0, 3)), 524, 740, -28)
    X.amb(norm(vento(8.0, 4)), 730, 954, -25)
    X.amb(norm(vento(5.0, 5)), 944, 1082, -26)

    # Cena A: verbo trocado -> guerra
    X(pop(480, 1150), 25, -14, -.1)
    X(estalo(260, 900), 48, -14, .1)
    X(baque(.45, 55, 1), 70, -10)

    # Cena B: 1889, assinatura, podia vs devia
    X(tinido(900, 1), 131, -16)
    X(madeira(180, 1), 191, -15)
    X(pop(520, 1250), 326, -14, -.2)
    X(baque(.38, 65, 2), 447, -11, .2)
    X(estalo(320, 980), 478, -15, -.2)

    # Cena C: carta recusada, golpe, tratado rasgado, Jamais!
    X(madeira(220, 2), 551, -14, .2)
    X(pop(600, 1400), 616, -13, -.1)
    X(estalo(200, 1300), 651, -10)
    X(baque(.48, 52, 3), 700, -10)

    # Cena D: marcha italiana, Adua, debandada
    for q in range(738, 800, 12):
        X(passo(1), q, -17, -.3)
    X(baque(.5, 50, 4), 831, -11)
    X(baque(.45, 58, 5), 855, -11, .2)
    X(estalo(280, 1100), 873, -12)
    for q in range(875, 935, 10):
        X(passo(2), q, -16, -.2)

    # Cena E: vitoria e comemoracao
    X(viva(2.2, 1), 1013, -12)
    X(aplauso(2.0, 2), 1018, -15)

def musica(Mu):
    m = Mu(15, 6)  # 120 BPM (15 quadros/batida -> 73 batidas para 1083 quadros)
    t = m.toca
    # 76 batidas: leve e curiosa no inicio, tensa no golpe/invasao, triunfante no fim
    prog_leve = ['D3 F4 A4 D5', 'A2 E4 A4 C#5', 'Bb2 D4 F4 Bb4', 'A2 E4 G4 A4']
    prog_tensa = ['D3 F4 A4 D5', 'C3 E4 G4 C5', 'Bb2 D4 F4 Bb4', 'A2 E4 G#4 A4']
    prog_fim = ['D3 F#4 A4 D5', 'G2 G4 B4 D5', 'A2 E4 A4 C#5', 'D3 F#4 A4 D5']

    for i in range(76):
        # silencio dramatico perto de "Jamais!" (q690-715 -> batidas 46..47)
        if 46 <= i <= 47:
            continue
        if i < 28:
            c = prog_leve[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .6, .85, g=-13)
            m.ac('dedo', pizz, i + .5, c.split()[1:], .28, .75, g=-17, pan=.2)
            t('perc', bumbo, i, None, None, .7 if i % 2 == 0 else .45, g=-16)
        elif i < 64:
            c = prog_tensa[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .75, .95, g=-12)
            m.ac('cordas', arco, i, c.split()[1:], .85, .65, g=-18, pan=-.15)
            t('perc', timpano, i, 'D2' if i % 2 == 0 else 'A1', .4, .85, g=-15)
            if i >= 48:
                t('perc', caixa_, i + .5, None, None, .6, g=-18)
        else:
            c = prog_fim[(i // 4) % 4]
            t('baixo', baixo, i, c.split()[0], .8, .95, g=-12)
            m.ac('sopro', metal_, i, c.split()[1:], .7, .7, g=-17, pan=.15)
            t('perc', bumbo, i, None, None, .85, g=-14)
            t('perc', caixa_, i + .5, None, None, .65, g=-17)

    m.mel('sopro', fagote, 0, 'D4:1 F4:.5 A4:.5 G4:1 F4:.5 E4:.5 D4:1.5 A3:.5 D4:2', oit=0, g=-19, pan=-.15, rev=-10)
    m.mel('sopro', metal_, 64, 'D4:.5 F#4:.5 A4:1! B4:.5 A4:.5 D5:2! A4:.5 F#4:.5 D5:2!', oit=0, g=-18, pan=.1, rev=-10)
    return m
