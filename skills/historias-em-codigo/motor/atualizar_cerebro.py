"""Publica o Cérebro do Estúdio (referencias/CEREBRO.md) no GitHub depois de cada vídeo.

Uso:
    python motor/atualizar_cerebro.py "Cérebro: lições do vídeo <slug>" [--incluir caminho/relativo ...]

- Clona o repositório numa pasta temporária.
- Copia o CEREBRO.md da instalação local (e os arquivos passados em --incluir, relativos à pasta da skill).
- Faz commit e push na main (com pull --rebase antes, caso outro chat tenha publicado no meio).
- No fim, lista os arquivos que ainda diferem entre a instalação local e o GitHub.
"""
import argparse
import filecmp
import os
import shutil
import subprocess
import sys
import tempfile

REPO = "https://github.com/qualsuachance/historias-em-codigo-darkclips.git"
SUB = os.path.join("skills", "historias-em-codigo")
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IGNORAR = {".venv", "__pycache__", ".git"}


def git(*args, cwd):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} falhou:\n{r.stdout}\n{r.stderr}")
    return r.stdout.strip()


def diferencas(a, b, rel=""):
    out = []
    cmp = filecmp.dircmp(os.path.join(a, rel), os.path.join(b, rel), ignore=list(IGNORAR))
    out += [os.path.join(rel, f) + "  (só local)" for f in cmp.left_only]
    out += [os.path.join(rel, f) + "  (só no GitHub)" for f in cmp.right_only]
    for f in cmp.common_files:
        if not filecmp.cmp(os.path.join(a, rel, f), os.path.join(b, rel, f), shallow=False):
            out.append(os.path.join(rel, f) + "  (diferente)")
    for d in cmp.common_dirs:
        out += diferencas(a, b, os.path.join(rel, d))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mensagem")
    ap.add_argument("--incluir", nargs="*", default=[],
                    help="outros arquivos da skill (relativos à pasta da skill) para publicar junto")
    a = ap.parse_args()

    arquivos = [os.path.join("referencias", "CEREBRO.md")] + a.incluir
    for f in arquivos:
        if not os.path.isfile(os.path.join(SKILL_DIR, f)):
            sys.exit(f"ERRO: não achei {f} em {SKILL_DIR}")

    tmp = tempfile.mkdtemp(prefix="cerebro_")
    try:
        git("clone", "--depth", "20", REPO, tmp, cwd=SKILL_DIR)
        alvo = os.path.join(tmp, SUB)
        for f in arquivos:
            dst = os.path.join(alvo, f)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(os.path.join(SKILL_DIR, f), dst)
            git("add", os.path.join(SUB, f).replace("\\", "/"), cwd=tmp)
        if not git("status", "--porcelain", cwd=tmp):
            print("Nada mudou: o GitHub já tem este cérebro.")
        else:
            ident = []
            if subprocess.run(["git", "config", "user.email"], cwd=tmp,
                              capture_output=True).returncode != 0:
                ident = ["-c", "user.name=qualsuachance",
                         "-c", "user.email=qualsuachance@users.noreply.github.com"]
            git(*ident, "commit", "-m", a.mensagem, cwd=tmp)
            git("pull", "--rebase", "origin", "main", cwd=tmp)
            git("push", "origin", "HEAD:main", cwd=tmp)
            print("OK publicado no GitHub:", git("log", "--oneline", "-1", cwd=tmp))
        dif = diferencas(SKILL_DIR, alvo)
        if dif:
            print("\nAtenção: a instalação local ainda difere do GitHub nestes arquivos:")
            for d in dif:
                print("  -", d)
            print("Publique os que foram alterados de propósito com --incluir, ou avise o usuário.")
        else:
            print("Instalação local igual ao GitHub.")
    except RuntimeError as e:
        sys.exit(f"ERRO: {e}\nO CEREBRO.md local continua atualizado; avise o usuário.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
