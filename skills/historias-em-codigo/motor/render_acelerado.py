#!/usr/bin/env python3
"""render_acelerado.py : render acelerado oficial (1 Blender EEVEE=1 dedicado esc=35 am=2 + compoe 540x960 em todos os nucleos em pipeline + monta_v3 saindo em 1080x1920 Full HD).

Uso:
  python render_acelerado.py <pasta_projeto> [saida_final.mp4] [--esc3d 35] [--am 2] [--previa] [--cenas S03,S17]

--previa : MP4 de aprovacao em 540x960 (sem upscale), padrao <nome>_previa.mp4. Full HD so depois da aprovacao.
--cenas  : renderiza so estas cenas; as outras reaproveitam _final/k540 ja prontas.
"""
import argparse, os, sys, time, shutil, subprocess as sp
from concurrent.futures import ThreadPoolExecutor

MOTOR = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(MOTOR)
sys.path[:0] = [SKILL, MOTOR]

import historia

def assinatura(hist, esc3d, am):
    """md5 de plano.py + mundo.py + parametros do 3D: muda quando a cena 3D muda"""
    import hashlib
    h = hashlib.md5(f'{esc3d}|{am}'.encode())
    for n in ('plano.py', 'mundo.py'):
        pa = os.path.join(hist, n)
        if os.path.exists(pa): h.update(open(pa, 'rb').read())
    return h.hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('pasta', help='Pasta do projeto da historia')
    p.add_argument('saida', nargs='?', help='Caminho do MP4 final (padrao: <pasta>/<nome>_final.mp4)')
    p.add_argument('--esc3d', type=int, default=35, help='Escala 3D no Blender (padrao: 35)')
    p.add_argument('--am', type=int, default=2, help='Amostras base EEVEE (padrao: 2)')
    p.add_argument('--previa', action='store_true', help='Sai em 540x960 para aprovacao (sem upscale)')
    p.add_argument('--cenas', default='', help='Lista S01,S02 para renderizar so essas cenas')
    p.add_argument('--so-montar', action='store_true', help='Nao renderiza nada, so monta com o k540 existente')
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
    if a.cenas:
        quer = {c.strip() for c in a.cenas.split(',') if c.strip()}
        falta = quer - {i[0] for i in itens}
        if falta:
            sys.exit(f'Cenas inexistentes no plano: {sorted(falta)}')
        sem_k = [cl for cl, _, _ in itens if cl not in quer and not os.path.isdir(os.path.join(K, cl))]
        if sem_k:
            sys.exit(f'Sem k540 pronto para: {sem_k} (inclua em --cenas)')
        itens = [i for i in itens if i[0] in quer]
    if a.so_montar:
        itens = []
    print(f'Render acelerado: {len(itens)} cenas | 1 Blender EEVEE=1 (esc={a.esc3d}, am={a.am}) + compoe 540x960 ({CPUS} nucleos)...', flush=True)

    futs = []
    with ThreadPoolExecutor(max_workers=1) as cpu_pool:
        for cl, q0, q1 in itens:
            t0 = time.time()
            out_c = os.path.join(SAI, cl)
            log = os.path.join(SAI, f'_{cl}.txt')
            qs = f'{q0}-{q1}'
            shutil.rmtree(os.path.join(K, cl), ignore_errors=True)  # sem quadros velhos de outra versao da cena
            # 3D velho de outra versao do plano/mundo seria reaproveitado pelo PULA do cena3: compara a assinatura
            ass = assinatura(HIST, a.esc3d, a.am)
            arq = os.path.join(out_c, '_assinatura.txt')
            if os.path.isdir(out_c) and (not os.path.exists(arq) or open(arq).read().strip() != ass):
                shutil.rmtree(out_c, ignore_errors=True); print(f'[3D] {cl}: quadros 3D de outra versao apagados', flush=True)
            os.makedirs(out_c, exist_ok=True); open(arq, 'w').write(ass)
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

    suf = '_previa.mp4' if a.previa else '_final.mp4'
    mp4 = os.path.abspath(a.saida) if a.saida else os.path.join(HIST, os.path.basename(HIST) + suf)
    res = '540x960 (previa)' if a.previa else '1080x1920'
    print(f'{len(itens)} cenas renderizadas em {(time.time()-t_all)/60:.1f} min. Montando {res} com monta_v3...', flush=True)
    r3 = sp.run([PY, 'monta_v3.py', HIST, K, mp4, '--esc', '0.5'] + (['--previa'] if a.previa else []), cwd=MOTOR, env=env)
    if r3.returncode != 0:
        sys.exit(f'Erro na montagem final (rc={r3.returncode})')
    print(f'CONCLUIDO: {mp4} (total {(time.time()-t_all)/60:.1f} min)', flush=True)

if __name__ == '__main__':
    main()
