#!/usr/bin/env python3
"""publicar_darkclips.py : entrega video final, thumbnail, roteiro.txt e publicacao.md na plataforma local Dark Clip Studio.

Uso:
  python publicar_darkclips.py <pasta_projeto> <slug> [--destino "D:\\Antigravity - DarkClips\\projetos"]
"""
import argparse, glob, os, shutil, sys

PADRAO_DEST = os.environ.get('DARKCLIPS_PROJETOS', r'D:\Antigravity - DarkClips\projetos')

def acha(pasta, padroes):
    for p in padroes:
        L = sorted(glob.glob(os.path.join(pasta, p)))
        if L:
            return L[-1]
    return None

def publicar(pasta, slug, destino=PADRAO_DEST):
    pasta = os.path.abspath(pasta)
    out = os.path.join(destino, slug)
    os.makedirs(out, exist_ok=True)

    mp4 = acha(pasta, [f'{slug}_final.mp4', f'{slug}-final.mp4', '*-final.mp4', '*_final.mp4', '*.mp4'])
    thumb = acha(pasta, [f'{slug}_thumb.png', '*_thumb.png', 'thumb.png'])
    pub = acha(pasta, ['publicacao.md'])
    rot = acha(pasta, ['roteiro.txt', 'roteiro.tsv'])

    if not mp4:
        sys.exit(f'Nenhum arquivo .mp4 encontrado em {pasta}')

    shutil.copy2(mp4, os.path.join(out, f'{slug}_final.mp4'))
    print('OK video:      ', os.path.join(out, f'{slug}_final.mp4'))

    if thumb:
        shutil.copy2(thumb, os.path.join(out, f'{slug}_thumb.png'))
        print('OK thumbnail:  ', os.path.join(out, f'{slug}_thumb.png'))
    if pub:
        shutil.copy2(pub, os.path.join(out, 'publicacao.md'))
        print('OK publicacao: ', os.path.join(out, 'publicacao.md'))
    if rot:
        shutil.copy2(rot, os.path.join(out, 'roteiro.txt'))
        print('OK roteiro:    ', os.path.join(out, 'roteiro.txt'))

    print('\nPublicado na plataforma Dark Clip Studio -> http://localhost:4310')

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', help='Pasta do projeto do video')
    p.add_argument('slug', help='Slug do video (ex: tratado-wuchale)')
    p.add_argument('--destino', default=PADRAO_DEST, help='Pasta projetos/ do Dark Clip Studio')
    a = p.parse_args()
    publicar(a.pasta, a.slug, a.destino)
