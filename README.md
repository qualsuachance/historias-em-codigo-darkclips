# Histórias em Código — DarkClips Pro

Skill completa e personalizada para produzir Shorts, Reels e TikToks animados (**personagens 2D expressivos em cenários 3D no Blender 5**) com integração direta à plataforma local **Dark Clip Studio** (`D:\Antigravity - DarkClips`).

## Como usar em um novo chat

Basta abrir um novo chat e enviar:

```text
Instala a skill deste repositório: https://github.com/qualsuachance/historias-em-codigo-darkclips. Confere se o meu computador tem o Blender 5, o FFmpeg e o Python. O que faltar, me explica e instala com a minha permissão. No fim, roda o teste da história simples e me mostra a imagem.
```

## O que vem pronto nesta skill

- **Motor 3D/2D completo (`skills/historias-em-codigo/motor/`)** já corrigido para Windows + GTX/CPU:
  - `refina.py` com modo acelerado `EEVEE=1` (~12× mais rápido que Cycles) + `CUDA`/CPU com todos os núcleos.
  - `voz.py` com `faster-whisper` em `cpu`/`int8` e `requirements.txt` com `av<16` + `edge-tts`.
  - `monta_v3.py` com **transições diversificadas** (`zoom_in`, `whip_pan` com motion blur, `corte` seco e no máximo 3 objetos 3D na lente).
  - `gerar_thumb.py` — gerador reutilizável de **thumbnail 1080×1920** no padrão Shorts (personagem centralizado + headline em 2 linhas no topo).
  - `publicar_darkclips.py` — publica automaticamente `<slug>_final.mp4`, `<slug>_thumb.png`, `publicacao.md` e `roteiro.txt` na pasta `D:\Antigravity - DarkClips\projetos\<slug>\` para aparecer direto no **Dark Clip Studio** (`http://localhost:4310`).
- **Referências completas (`skills/historias-em-codigo/referencias/`):** `PADRAO.md`, `PECAS.md`, `ROTEIRO.md`, `MOVIMENTO.md`, `REGRAS_ESTUDIO.md`, `elenco.jpg` e `expressoes.jpg`.
- **Modelos prontos (`skills/historias-em-codigo/modelos/`):** `simples` (teste rápido) e `tratado-wuchale` (referência ouro de 18 planos curtos de 1,5–2,0 s, ações literais, coroa imperial, mapa 3D integrado e transições variadas).
