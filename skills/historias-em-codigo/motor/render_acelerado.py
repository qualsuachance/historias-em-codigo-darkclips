#!/usr/bin/env python3
"""render_acelerado.py : UNICO comando oficial de render da skill Historias em Codigo Pro.

Trava obrigatoriamente:
  - 1 instancia dedicada do Blender por vez (nunca 2 Blenders brigando pela GPU!)
  - EEVEE=1 + resolucao 50% (540x960) no Blender e na composicao 2D
  - Todos os nucleos da CPU na composicao 2D (compoe.py)
  - Upscale automatico limpo para 1080x1920 Full HD (lanczos + unsharp) SO na montagem final (monta_v3.py)
  - Retoma automaticamente de onde parou se interrompido.

Uso:
  python render_acelerado.py <pasta_projeto> [saida_final.mp4]
"""
import argparse, glob, os, shutil, subprocess as sp, sys, time

MOTOR = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
CORES = os.cpu_count() or 8

def acha_blender():
    c = [os.environ.get('BLENDER'), shutil.which('blender'),
         '/Applications/Blender.app/Contents/MacOS/Blender',
         os.path.expanduser('~/Applications/Blender.app/Contents/MacOS/Blender')]
    c += sorted(glob.glob('C:/Program Files/Blender Foundation/*/blender.exe'), reverse=True)
    c += sorted(glob.glob('D:/Program Files/Blender Foundation/*/blender.exe'), reverse=True)
    c += ['/snap/bin/blender']
    return next((x for x in c if x and os.path.exists(x)), None)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('proj', help='Pasta do projeto da historia')
    p.add_argument('saida', nargs='?', default=None, help='Arquivo MP4 de saida (padrao: <slug>_final.mp4)')
    a = p.parse_args()

    proj = os.path.abspath(a.proj)
    slug = os.path.basename(proj)
    saida = os.path.abspath(a.saida) if a.saida else os.path.join(proj, f'{slug}_final.mp4')
    blender = acha_blender()
    if not blender:
        sys.exit('Blender nao encontrado. Configure a variavel BLENDER.')

    sys.path[:0] = [MOTOR, proj]
    import plano

    env = os.environ.copy()
    env['EEVEE'] = '1'
    env['BLENDER'] = blender

    sai = os.path.join(proj, '_render_acelerado')
    kdir = os.path.join(sai, 'k')
    os.makedirs(sai, exist_ok=True)

    print(f'Render acelerado: EEVEE=1 | 540x960 (50%) -> upscale final 1080x1920 | {CORES} nucleos CPU', flush=True)

    for cl, info in plano.CLIPES.items():
        x, y = info['q']
        n_q = y - x + 1
        kcl = os.path.join(kdir, cl)
        if os.path.isdir(kcl) and len([f for f in os.listdir(kcl) if f.startswith('q') and f.endswith('.jpg')]) >= n_q:
            print(f'=== Cena {cl} ja pronta ({n_q} quadros, pulando) ===', flush=True)
            continue

        t0 = time.time()
        print(f'=== Cena {cl} (q{x}-{y}, {n_q} quadros em 540x960 EEVEE) ===', flush=True)
        log_path = os.path.join(sai, f'_{cl}.txt')
        with open(log_path, 'w', encoding='utf-8') as f:
            r = sp.run(
                [blender, '-b', '--factory-startup', '-P', 'cena3.py', '--', proj, cl, os.path.join(sai, cl), '50', '8', f'{x}-{y}'],
                cwd=MOTOR, env=env, stdout=f, stderr=sp.STDOUT, stdin=sp.DEVNULL
            )
        if r.returncode:
            txt = open(log_path, encoding='utf-8', errors='replace').read()
            sys.exit(f'Erro Blender cena {cl}:\n' + txt[-1500:])

        r = sp.run([PY, 'compoe.py', proj, cl, 'tudo', '0.5', sai, kdir, str(CORES)],
                   cwd=MOTOR, env=env, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'Erro compoe cena {cl}:\n' + r.stdout[-1200:] + r.stderr[-1200:])
        print(f'   -> {cl} pronta em {time.time() - t0:.0f} s', flush=True)

    print('=== Montando video final com transicoes diversificadas + upscale automatico 1080x1920 Full HD ===', flush=True)
    r = sp.run([PY, os.path.join(MOTOR, 'monta_v3.py'), proj, kdir, saida, '--esc', '0.5'], cwd=MOTOR, env=env)
    if r.returncode:
        sys.exit('Erro na montagem final.')
    print('PRONTO (1080x1920 Full HD):', saida, flush=True)

if __name__ == '__main__':
    main()
