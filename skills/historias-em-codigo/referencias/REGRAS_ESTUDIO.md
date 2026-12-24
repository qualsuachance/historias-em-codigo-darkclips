# Regras do Estúdio — Padrão Validado (v5)

Estas regras consolidam todos os ajustes de direção de arte, narrativa, áudio, performance no Windows e integração com a plataforma **Dark Clip Studio**, refinados diretamente contra as referências visuais de alta performance.

## 1. Pesquisa de Histórias 100% Inéditas em Vídeo
- **Filtro obrigatório de ineditismo:** além de conferir a biblioteca local (`D:\Antigravity - DarkClips\projetos`), pesquisar cada tema candidato em `site:youtube.com`, `site:tiktok.com` e `site:instagram.com`. **Descartar temas já saturados em Shorts/Reels/TikTok.**
- **Fontes profundas:** minerar arquivos jornalísticos e acadêmicos (*JSTOR Daily*, *Smithsonian*, *The Public Domain Review*, *Der Spiegel*, *Atlas Obscura*, *Arquivo S*) e confirmar cada fato em **pelo menos 2 fontes independentes** (salvas em `fontes.md`).
- **Formatos aceitos:** 35–40 s (~90 palavras) ou **60–80 s (~195–215 palavras)**, sempre com versão limpa + versão marcada para **ElevenLabs v3**.

## 2. Ritmo, Decupagem e Continuidade Espacial
- **Planos curtos de 1,2 a 2,2 segundos:** um short de 35–40 s tem 16–20 planos; um short de **60–80 s tem 40–48 planos distintos** distribuídos em **8 a 10 locações 3D diferentes** (evitar repetir o mesmo cenário de fundo várias vezes seguidas).
- **Ação 100% literal sincronizada com a narração:**
  - Entrada em prédio/igreja → fachada externa com **porta real aberta revelando o interior** (NUNCA retângulo branco estourado tampando porta ou janela!).
  - Tirar sapatos / pisar em vidro → close baixo de corpo inteiro tirando os sapatos + par 3D no chão + cacos triangulares especulares.
  - Fuga de trem → **animar o trem com `chaves(grupo, 'location', ...)`** + plano **dentro da janela do vagão em movimento** com paisagem passando lá fora (NUNCA personagem correndo ao lado de trem parado!).
  - Final variado → nunca repetir 3–4 planos iguais do personagem andando de costas; alternar saída, afastamento, ficha/arquivo em branco e cenário vazio final.
- **Continuidade espacial:** não teletransportar o personagem do nada para outra locação sem transição narrativa; usar elementos de imaginação dentro da própria cena (ex.: coroa dourada flutuante).
- **Zero cabeça cortada:** em planos baixos ou médios, enquadrar sempre com folga acima da cabeça (ou usar insert focado 100% no objeto).
- **Curvas contínuas (`MOVIMENTO.md`):** usar `pico`, `suave`, `freio`, `arr` e `geo` — nunca velocidade constante e nunca câmera parada.

## 3. Personagens Originais, Expressões e Limpeza Visual
- **Personagem 100% original (zero reciclagem de barba/cabelo):** nunca derivar protagonista de `EL['otis']` herdando `cab` marrom + `barba` (gera "dois cabelos"). Definir `cab`/`cab2` próprios e `barba=None` (ou bigode/barba exclusiva).
- **Cabelo natural (zero cara de coroa):** desenhar cabelos cacheados/volumosos com múltiplos círculos/elipses sobrepostos em 2 passadas (1ª passada: contorno externo único em `TR`; 2ª passada: preenchimento em degradê quente + arcos sutis de volume), centrados em `YH = 0.0`.
- **NÃO usar palavras soltas / títulos grandes coloridos** (`titulo(...)`) na tela.
- **Uso econômico de `?` e `!`:** no máximo **2 a 3 picos** por vídeo; no restante, expressar choque/pânico/malícia com **expressões faciais exageradas** (`dict(o='anel', pu=.020, b='grade')`, `b='o'`, `suor`, linhas de impacto).
- **Mapas, quadros e murais:** integrados como objetos 3D no Blender (`pecas3.tela` em moldura/cavalete atrás do personagem, mural de cortiça com recortes, relógio de parede).

## 4. Cenários 3D Ricos, Iluminação Dramática e Props 3/4
- **Iluminação de interiores com contraste quente/frio:** baixar `amb` para `0.32–0.46` (evitar interiores lavados/uniformes) e usar luzes focais quentes (luminária de banqueiro, holofote, lampião) contra luz fria lateral/lunar + `vinheta = 0.28`.
- **Arquitetura rica:** telhados em duas águas, lambris de madeira, janelas com caixilhos (`emi <= 0.75`, nunca branco estourado!), estantes fechadas até o teto e **saia frontal de madeira em mesas** (`z = 0.12..0.82`) para oclusão limpa das pernas.
- **Props 3D reais + 2D em perspectiva 3/4:** promover objetos de mesa/chão para 3D real no Blender (cacos triangulares especulares, sacos de estopa `torno`, moedas, caixa registradora, frascos torneados, sapatos 3D) e desenhar props 2D de mão em **perspectiva 3/4 com espessura lateral, degradê, brilho especular e alto contraste** contra o fundo (ex.: frasco azul-cobalto na parede verde-água, jornal curvado `1.5×–1.65×`).

## 5. Pés Firmes no Chão e Zero Atravessamento
- **Todos os pisos caminháveis nivelados em `z = 0.000`:** plataformas de estação, tapetes (`z = 0.002`), estradas e buracos nunca podem elevar o piso acima de `z = 0.002` onde atores pisam, nem ter buracos sob os pés dos atores.
- **Câmera nivelada (`g = 0`):** nunca usar Dutch tilt (`g != 0`).
- **Sombras de contato sempre ativas (`pes='passo'`):** nunca usar `pes='fixo'`.
- **Folga real em mesas/balcões:** manter `frente = 0` e posicionar personagens com folga real atrás/à frente e separados em X para nunca um personagem tampar o outro.

## 6. Transições Diversificadas (`motor/monta_v3.py`)
- **Máximo 3 objetos 3D cruzando a lente** (`tronco`, `coluna`, `caixotes`, `barris`) em todo o vídeo — apenas nas grandes trocas de locação.
- **Demais cortes:** alternar entre `zoom_in`, `whip_pan` (motion blur horizontal) e `corte` seco.

## 7. Auditoria Multiagentes + Folha Completa Antes do Render
- Antes de renderizar o vídeo completo, gerar **folha completa de prova do 1º ao último segundo** (`historia.py prova <pasta>`, 1 quadro por plano) e rodar **2 agentes críticos em paralelo**:
  1. **Diretor de Animação & Continuidade Crítico** (enquadramento, cabeça, cabelo, continuidade espacial, movimento de veículos, expressões e ritmo).
  2. **Diretor de Arte 3D & Props Crítico** (props 3D/2D em 3/4, contraste de luz, arquitetura e oclusão/pés).
- Apresentar a folha completa de aprovação ao usuário antes de disparar o render final.
- **Ajustes pontuais pós-render:** para corrigir 1 cena isolada ou o áudio, renderizar **apenas aquela cena** e fazer emenda cirúrgica via FFmpeg + novo `mix.wav`, sem re-renderizar o filme inteiro.

## 8. Áudio Natural e Equilibrado
- **SFX orgânicos e discretos (`-20` a `-26 dB`):** evitar *pops* e *tinidos* sintéticos estridentes; priorizar passos, madeira, vapor, aplausos suaves e `baque` bem controlado.
- **Música de fundo mais baixa (`-18` a `-24 dB`):** deixar a voz do ElevenLabs dominar com folga (**11–15 dB acima do fundo**), mix final em `-14,00 LUFS`.
- **Whisper no Windows:** `voz.py` usa `device='cpu'` com `int8` e `av<16`.

## 9. Render Acelerado Real no Windows (`motor/render_acelerado.py`)
- **1 única instância dedicada do Blender (`EEVEE=1`, `esc=35`, `am=2`):** nunca rodar 2 Blenders simultâneos brigando pela mesma GPU.
- **Pipeline GPU + CPU em paralelo:** enquanto o Blender renderiza a próxima cena 3D, `compoe.py` compõe a cena anterior em **metade da resolução (`0.5` = `540×960`) usando todos os núcleos da CPU (`os.cpu_count()`)**.
- **Saída Full HD 1080×1920:** `monta_v3.py --esc 0.5` faz o upscale final Lanczos + sharpen + `bt709` entregando o MP4 pronto em **1080×1920 (30 FPS, AAC 256k)**.

## 10. Thumbnail Padronizada & Publicação na Dark Clip Studio
- **Thumbnail (`motor/gerar_thumb.py`):** 1080×1920 a partir de 1 frame limpo (sem legenda, renderizado em `1080×1920`) com headline curta em 2 linhas dentro da área segura 4:5 (`--pos baixo` recomendado para não cobrir rosto/cabelo).
- **Publicação (`motor/publicar_darkclips.py`):** copia `<slug>_final.mp4`, `<slug>_thumb.png`, `publicacao.md` e `roteiro.txt` para `D:\Antigravity - DarkClips\projetos\<slug>\` (`http://localhost:4310`).
- **Limpeza:** sempre apagar pastas temporárias (`_prova`, `_rascunho*`, `_final*`, `_patch*`) após aprovação.

## 11. Cérebro do Estúdio (`referencias/CEREBRO.md`)
- **Ler no início de todo vídeo** e **atualizar no fim de todo vídeo** (diário + lições), publicando no GitHub com `motor/atualizar_cerebro.py`. Cada vídeo é feito num chat separado: o cérebro é a única memória entre eles.
