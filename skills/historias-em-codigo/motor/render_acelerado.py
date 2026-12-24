#!/usr/bin/env python3
"""render_acelerado.py : render acelerado oficial (1 Blender EEVEE=1 dedicado esc=35 am=2 + compoe 540x960 em todos os nucleos em pipeline + monta_v3 saindo em 1080x1920 Full HD).

Uso:
  python render_acelerado.py <pasta_projeto> [saida_final.mp4] [--esc3d 35] [--am 2]
"""
import argparse, os, sys, time, subprocess as sp
from concurrent.futures import ThreadPoolExecutor

MOTOR = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(MOTOR)
sys.path[:0] = [SKILL, MOTOR]

import historia

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', help='Pasta do projeto da historia')
    p.add_argument('saida', nargs='?', help='Caminho do MP4 final (padrao: <pasta>/<nome>_final.mp4)')
    p.add_argument('--esc3d', type=int, default=35, help='Escala 3D no Blender (padrao: 35)')
    p.add_argument('--am', type=int, default=2, help='Amostras base EEVEE (padrao: 2)')
    a = p.parse_args()

    HIST = os.path.abspath(a.pasta)
    sys.path.insert(0, HIST)
    import plano

    BLENDER = historia.blender()
    if not BLENDER:
        sys.exit('Blender nao encontrado. Rode: historia.py verificar')
    PY = sys.executable
    CPUS = str(os.cpu_count() or 8)
    SAI = os.path.join(HIST, '_final')
    K   = os.path.join(SAI, 'k540')
    os.makedirs(SAI, exist_ok=True)
    os.makedirs(K, exist_ok=True)

    env = os.environ.copy()
    env['EEVEE'] = '1'

    def compoe_clipe(cl, nq):
        t0 = time.time()
        r2 = sp.run([PY, 'compoe.py', HIST, cl, 'tudo', '0.5', SAI, K, CPUS], cwd=MOTOR, capture_output=True, text=True)
        if r2.returncode != 0:
            raise RuntimeError(f'compoe falhou em {cl}:\n{r2.stdout[-800:]}\n{r2.stderr[-800:]}')
        print(f'   [2D 540x960] {cl} ({nq}q): {time.time()-t0:.1f}s', flush=True)

    t_all = time.time()
    itens = [(cl, pp['q'][0], pp['q'][1]) for cl, pp in plano.CLIPES.items()]
    print(f'Render acelerado: {len(itens)} cenas | 1 Blender EEVEE=1 (esc={a.esc3d}, am={a.am}) + compoe 540x960 ({CPUS} nucleos)...', flush=True)

    futs = []
    with ThreadPoolExecutor(max_workers=1) as cpu_pool:
        for cl, q0, q1 in itens:
            t0 = time.time()
            out_c = os.path.join(SAI, cl)
            log = os.path.join(SAI, f'_{cl}.txt')
            qs = f'{q0}-{q1}'
            for _ in range(3):
                with open(log, 'w', encoding='utf-8') as f:
                    r = sp.run([BLENDER, '-b', '--factory-startup', '-P', 'cena3.py', '--', HIST, cl, out_c, str(a.esc3d), str(a.am), qs],
                               cwd=MOTOR, env=env, stdout=f, stderr=sp.STDOUT, stdin=sp.DEVNULL)
                if r.returncode != 0:
                    raise RuntimeError(f'Blender falhou em {cl} (rc={r.returncode})')
                rr = sp.run([PY, 'ruins.py', SAI, cl, '--apaga'], cwd=MOTOR, capture_output=True, text=True).stdout
                if rr.split()[:1] == ['0']:
                    break
            nq = q1 - q0 + 1
            dt = time.time() - t0
            print(f'[3D OK] {cl} ({nq}q): {dt:.1f}s ({dt/nq:.2f}s/q)', flush=True)
            futs.append(cpu_pool.submit(compoe_clipe, cl, nq))

        for f in futs:
            f.result()

    mp4 = os.path.abspath(a.saida) if a.saida else os.path.join(HIST, os.path.basename(HIST) + '_final.mp4')
    print(f'Todas as {len(itens)} cenas prontas em {(time.time()-t_all)/60:.1f} min. Montando 1080x1920 com monta_v3...', flush=True)
    r3 = sp.run([PY, 'monta_v3.py', HIST, K, mp4, '--esc', '0.5'], cwd=MOTOR, env=env)
    if r3.returncode != 0:
        sys.exit(f'Erro na montagem final (rc={r3.returncode})')
    print(f'CONCLUIDO: {mp4} (total {(time.time()-t_all)/60:.1f} min)', flush=True)

if __name__ == '__main__':
    main()
