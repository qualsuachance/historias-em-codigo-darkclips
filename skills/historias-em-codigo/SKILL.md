---
name: historias-em-codigo
description: >-
  Cria Shorts, Reels e TikToks de histórias absurdas e reais no estilo "palitinhos 2D em mundo 3D"
  (cabeça oval branca, contorno marrom-ameixa, cenário 3D pintado no Blender 5, câmera contínua,
  transições diversificadas, legenda palavra por palavra, thumbnail padronizada e publicação automática
  na plataforma Dark Clip Studio). Use quando a pessoa pedir um short animado, uma história animada,
  instalar/testar o motor, achar histórias reais, montar cenas, gerar thumbnail ou publicar na Dark Clip Studio.
---

# Histórias em Código — Edição DarkClips Pro (v5)

`SKILL_DIR` é a pasta deste arquivo. No Windows, use sempre o Python do ambiente virtual `SKILL_DIR/.venv/Scripts/python.exe` (ou `python3` no Mac/Linux).

Leia antes de criar qualquer cena:
- **[CEREBRO.md](./referencias/CEREBRO.md) — LEIA PRIMEIRO, em todo vídeo.** Memória do estúdio com as lições de cada vídeo já feito (render, câmera, som, thumbnail, pedidos do usuário). As lições valem como regra e se sobrepõem ao resto quando houver conflito.
- [PADRAO.md](./referencias/PADRAO.md) — estilo em números (1080×1920, 30 fps, traço, luz, som)
- [PECAS.md](./referencias/PECAS.md) — elenco, expressões, roupas, chapéus, cenários e props 3D
- [ROTEIRO.md](./referencias/ROTEIRO.md) — estrutura em 7 partes (35–40 s ~90 palavras ou 60–80 s ~200 palavras)
- [MOVIMENTO.md](./referencias/MOVIMENTO.md) — curvas de câmera contínua (`pico`, `suave`, `freio`, `arr`, `geo`)
- [REGRAS_ESTUDIO.md](./referencias/REGRAS_ESTUDIO.md) — regras obrigatórias v5 (ineditismo em redes sociais, 40–48 planos curtos, personagem original, portas/janelas reais, veículos animados, props 3D/3/4, iluminação dramática, 2 agentes críticos, áudio natural, `render_acelerado.py`, thumbnail e Dark Clip Studio)

## Fluxo completo de produção

Mostre o resultado e espere aprovação nos passos marcados com ✋.

1. **Computador (`historia.py verificar`).**
   - Confere Python ≥ 3.10, Blender ≥ 5.0 (busca em `PATH`, `BLENDER`, `C:\Program Files\Blender Foundation` e `D:\Program Files\Blender Foundation`), FFmpeg e pacotes do `motor/requirements.txt` (incluindo `av<16` para `faster-whisper` no Windows).
   - Pule esta verificação se o usuário avisar que o ambiente já está instalado.

2. **História Inédita e Roteiro ✋.**
   - Traga histórias reais e absurdas verificadas em **pelo menos 2 fontes independentes** (salve os links em `fontes.md`).
   - **Filtro obrigatório de ineditismo:** filtre candidatas contra `site:youtube.com`, `site:tiktok.com`, `site:instagram.com` e a biblioteca local do Dark Clip Studio para não repetir temas já explorados.
   - Escreva em **~90 palavras** (35–40 s) ou **195–215 palavras** (60–80 s), entregando versão limpa + versão pronta para o **ElevenLabs (v3)** com tags de emoção entre colchetes.

3. **Projeto (`historia.py nova NOME --de simples`).**
   - Salve `roteiro.tsv` (1 frase por linha), `roteiro.txt` e `fontes.md`.
   - Consulte `modelos/falso-principe-zulu/` (referência ouro **60–80 s**, 44 planos, 10 locações 3D, trem animado e janela do vagão) e `modelos/tratado-wuchale/` (referência ouro **35–40 s**, 18 planos).

4. **Voz (`historia.py voz NOME audio.mp3`) ✋.**
   - Aceita voz gravada, ElevenLabs ou voz sintética temporária (`edge-tts`).
   - Roda `faster-whisper` em `cpu` (`int8`) por padrão no Windows.
   - Copie o `NQ` exato devolvido para `plano.py`.

5. **Decupagem, Cenários 3D Ricos e Personagens Originais (1,2 a 2,2 s por plano).**
   - Quebre o short de 60–80 s em **40 a 48 planos curtos** (ou 16–20 em 35–40 s) em **8 a 10 locações 3D distintas**.
   - **Ação 100% literal e continuidade espacial:** portas abertas mostram interior real (zero blocos brancos estourados em portas/janelas); veículos andam com `chaves(...)` + plano dentro da janela; todos os pisos caminháveis nivelados em `z = 0.000`; mesas com saia frontal de madeira.
   - **Personagem original:** defina `cab`/`cab2` e cabelo natural em 2 passadas (`YH = 0.0`) sem copiar barba/cabelo de `EL['otis']`.
   - **Props 3D + 2D em 3/4** com degradê, espessura lateral e alto contraste; interiores com `amb = 0.32–0.46` e contraste quente/frio; máximo **2–3** `!`/`?` (usar expressões exageradas no resto) e **zero** `titulo(...)`.
   - **Transições diversificadas (`motor/monta_v3.py`):** no máximo **3** objetos 3D passando na lente (`tronco`, `coluna`, `caixotes`); alterne o resto entre `zoom_in`, `whip_pan` e `corte`.

6. **Folha Completa de Prova + Crítica de 2 Agentes + Aprovação ✋.**
   - Valide câmera contínua (`historia.py medir NOME`) e renderize a **folha completa do 1º ao último segundo** (`EEVEE=1`, `historia.py prova NOME --processos <N>`).
   - Rode **2 agentes críticos em paralelo** (*Diretor de Animação & Continuidade* + *Diretor de Arte 3D & Props*) auditando `prova.jpg` e o código contra as referências.
   - Aplique os ajustes, regenere a folha completa e apresente ao usuário para aprovação **antes** do render final.

7. **Áudio Natural + Render Acelerado (`motor/render_acelerado.py`).**
   - Rode `historia.py som NOME` (`-14,00 LUFS`) com SFX orgânicos/discretos (`-20` a `-26 dB`, sem *pops* sintéticos) e música ~5 dB mais baixa (voz 11–15 dB acima).
   - Renderize usando o script oficial acelerado (1 Blender `EEVEE=1` dedicado `esc=35 am=2` + `compoe.py` em `0.5` nos todos os núcleos em paralelo + `monta_v3.py --esc 0.5` saindo em **1080×1920 Full HD**):
     ```bash
     python "SKILL_DIR/motor/render_acelerado.py" <pasta_projeto> <slug>_final.mp4
     ```
   - Para ajustes pontuais pós-render (ex.: corrigir 1 cena ou o áudio), renderize **apenas aquela cena** e emende via FFmpeg sem re-renderizar o filme inteiro.

8. **Auditoria do MP4 Final + Thumbnail 1080×1920 + Publicação na Dark Clip Studio + Limpeza.**
   - Extraia uma folha de 36 quadros do MP4 final e inspecione visualmente via `read_file`.
   - Gere a thumbnail 1080×1920 a partir de 1 frame limpo (sem legenda) com `--pos baixo` (área segura 4:5):
     ```bash
     python "SKILL_DIR/motor/gerar_thumb.py" <frame_limpo.jpg> <slug>_thumb.png --linha1 "LINHA 1" --linha2 "LINHA 2!" --pos baixo
     ```
   - Escreva `publicacao.md` com as 4 seções (`## Título recomendado`, `## Alternativas`, `## Descrição` com hashtags e `## Tags`) e publique na **Dark Clip Studio**:
     ```bash
     python "SKILL_DIR/motor/publicar_darkclips.py" <pasta_projeto> <slug>
     ```
   - Apague pastas temporárias (`_prova`, `_rascunho*`, `_final*`, `_patch*`) após aprovação.

9. **Atualizar o Cérebro no GitHub (obrigatório, em TODO vídeo, sem precisar pedir).**
   Cada vídeo é feito em um chat separado; o que não for escrito aqui se perde.
   - Logo depois da publicação/limpeza, edite `referencias/CEREBRO.md`:
     - Acrescente 1 linha no topo do **Diário de vídeos** (data, slug, duração/planos, o que funcionou, o que corrigir).
     - Acrescente ou edite as **Lições consolidadas** com cada erro, correção, tempo de render e pedido do usuário deste vídeo (curto e acionável; se contradizer uma lição antiga, reescreva a antiga).
   - Publique no repositório e sincronize a instalação local:
     ```bash
     python "SKILL_DIR/motor/atualizar_cerebro.py" "Cérebro: lições do vídeo <slug>"
     ```
     O script clona o repositório numa pasta temporária, copia o `CEREBRO.md` local (e qualquer arquivo da skill que você tenha alterado de propósito, com `--incluir caminho/relativo`), faz commit e push na `main`, e confere que a instalação local ficou igual ao GitHub.
   - Se o push falhar (sem login do Git), avise o usuário com o erro e deixe o `CEREBRO.md` local já atualizado.
