---
name: historias-em-codigo
description: >-
  Cria Shorts, Reels e TikToks de histórias absurdas e reais no estilo "palitinhos 2D em mundo 3D"
  (cabeça oval branca, contorno marrom-ameixa, cenário 3D pintado no Blender 5, câmera contínua,
  transições diversificadas, legenda palavra por palavra, thumbnail padronizada e publicação automática
  na plataforma Dark Clip Studio). Use quando a pessoa pedir um short animado, uma história animada,
  instalar/testar o motor, achar histórias reais, montar cenas, gerar thumbnail ou publicar na Dark Clip Studio.
---

# Histórias em Código — Edição DarkClips Pro

`SKILL_DIR` é a pasta deste arquivo. No Windows, use sempre o Python do ambiente virtual `SKILL_DIR/.venv/Scripts/python.exe` (ou `python3` no Mac/Linux).

Leia antes de criar qualquer cena:
- [PADRAO.md](./referencias/PADRAO.md) — estilo em números (1080×1920, 30 fps, traço, luz, som)
- [PECAS.md](./referencias/PECAS.md) — elenco, expressões, roupas, chapéus, cenários e props 3D
- [ROTEIRO.md](./referencias/ROTEIRO.md) — estrutura em 7 partes (até 90 palavras, 35–40 s)
- [MOVIMENTO.md](./referencias/MOVIMENTO.md) — curvas de câmera contínua (`pico`, `suave`, `freio`, `arr`, `geo`)
- [REGRAS_ESTUDIO.md](./referencias/REGRAS_ESTUDIO.md) — regras obrigatórias do estúdio (ritmo 1,2–2,0 s, zero textos soltos, pés firmes, mapa 3D, transições variadas, ElevenLabs, thumbnail e Dark Clip Studio)

## Fluxo completo de produção

Mostre o resultado e espere aprovação nos passos marcados com ✋.

1. **Computador (`historia.py verificar`).**
   - Confere Python ≥ 3.10, Blender ≥ 5.0 (busca em `PATH`, `BLENDER`, `C:\Program Files\Blender Foundation` e `D:\Program Files\Blender Foundation`), FFmpeg e pacotes do `motor/requirements.txt` (incluindo `av<16` para compatibilidade do `faster-whisper` no Windows).
   - Faltou algo? Explique o que é, informe que é grátis e peça permissão antes de instalar.
   - Crie sempre o ambiente virtual em `SKILL_DIR/.venv`.

2. **História e Roteiro ✋.**
   - Traga histórias reais e absurdas verificadas em **pelo menos 2 fontes** (salve os links em `fontes.md`).
   - Escreva em **até 90 palavras** (35–40 s) no molde de `ROTEIRO.md`.
   - Entregue também o roteiro pronto para o **ElevenLabs (v3)** com tags de emoção entre colchetes (`[intrigued]`, `[sly]`, `[shouting, furious]`, etc.).

3. **Projeto (`historia.py nova NOME --de simples`).**
   - Salve `roteiro.tsv` (1 frase por linha), `roteiro.txt` e `fontes.md`.
   - Consulte `modelos/tratado-wuchale/` como referência ouro de 18 planos curtos, ações literais, painel 3D e transições diversificadas.

4. **Voz (`historia.py voz NOME audio.mp3`) ✋.**
   - Aceita voz gravada, ElevenLabs ou voz sintética temporária (`edge-tts`).
   - Roda `faster-whisper` em `cpu` (`int8`) por padrão no Windows (evita erro de `cublas64_12.dll`).
   - Copie o `NQ` exato devolvido para `plano.py`.

5. **Decupagem e Cenas (1,2 a 2,0 s por plano).**
   - Quebre o short de ~35–40 s em **16 a 20 planos curtos de 1,2 a 2,0 segundos**.
   - **Ação literal na tela:** se o roteiro diz *"assinam"*, mostre penas escrevendo e aperto de mão; se diz *"rasgou"*, mostre o papel rasgando em duas metades com pedaços voando; se diz *"no mapa"*, monte um painel 3D real no cenário atrás do personagem.
   - **Diversifique ângulos e curvas (`MOVIMENTO.md`):** alterne plongée, contra-plongée, close-up, over-the-shoulder e plano geral usando `pico`, `suave`, `freio`, `arr` e `geo`.
   - **Regras visuais rígidas (`REGRAS_ESTUDIO.md`):**
     - **ZERO palavras soltas / títulos grandes coloridos** (`titulo(...)`) na tela.
     - **Apenas `?` e `!`** (`exclama(...)`) em cima dos personagens.
     - Papéis/cartas nas mãos usam **símbolos visuais** (selo verde ✓, selo vermelho ✗, carimbo ✗), nunca palavras escritas.
     - **Pés firmes no chão:** use sempre `g = 0` nas câmeras, `pes='passo'` (para manter sombras de contato sob os sapatos!), `frente = 0` padrão, e posicione personagens com folga atrás/à frente de mesas (nunca dentro do tampo!).
     - **Transições diversificadas (`motor/monta_v3.py`):** use no máximo **3** objetos 3D passando na lente (`tronco`, `coluna`, `caixotes`) nas grandes mudanças de locação; alterne o restante entre `zoom_in`, `whip_pan` (motion blur horizontal) e `corte` seco.

6. **Prova rápida + Crítica Multiagentes (máx. 2 rodadas) ✋.**
   - Renderize `prova.jpg` com `EEVEE=1` (`historia.py prova NOME ...`) — leva ~1 a 2 minutos.
   - Abra `prova.jpg` e dê zoom nos quadros-chave para corrigir enquadramento, rostos obstruídos ou atravessamento de objetos.
   - Chame um agente **Diretor de Animação Crítico** para avaliar sem dó (máximo 2 rodadas até nota ≥ 9/10).

7. **Áudio e Render Acelerado OBRIGATÓRIO (`render_acelerado.py` -> 540×960 + upscale final 1080×1920).**
   - Rode `historia.py som NOME` (`-14,00 LUFS`).
   - **PROIBIDO renderizar o Blender ou o `compoe.py` em `1080×1920` (`esc=100` / `fator=1.0`), PROIBIDO rodar `historia.py final` e PROIBIDO abrir 2 instâncias do Blender em paralelo!**
   - **SEMPRE use exclusivamente o script oficial `motor/render_acelerado.py`:**
     ```bash
     python "SKILL_DIR/motor/render_acelerado.py" <pasta_projeto> <pasta_projeto>/<slug>_final.mp4
     ```
   - Ele trava automaticamente **1 Blender dedicado (`EEVEE=1`, `esc=50` = `540×960`)**, composição 2D em `0.5` usando **todos os núcleos da CPU**, transições diversificadas (`monta_v3.py`) e faz o **upscale limpo para `1080×1920` Full HD (`lanczos + unsharp`) somente na montagem final** (~10 s)!

8. **Thumbnail padronizada + Publicação automática na Dark Clip Studio + Limpeza.**
   - Gere a thumbnail 1080×1920 a partir do melhor frame centralizado (sem legenda) com headline curta em 2 linhas no topo:
     ```bash
     python "SKILL_DIR/motor/gerar_thumb.py" <frame_ou_mp4> <slug>_thumb.png --linha1 "LINHA 1" --linha2 "LINHA 2!"
     ```
   - Escreva `publicacao.md` com as 4 seções obrigatórias: `## Título recomendado`, `## Alternativas`, `## Descrição` (com 3–5 hashtags no fim) e `## Tags`.
   - Publique automaticamente na plataforma local **Dark Clip Studio** (`D:\Antigravity - DarkClips\projetos\<slug>\`):
     ```bash
     python "SKILL_DIR/motor/publicar_darkclips.py" <pasta_projeto> <slug>
     ```
   - Apague as pastas temporárias (`_prova`, `_rascunho*`, `_final*`, `cenas*`) após aprovação para liberar espaço em disco.
