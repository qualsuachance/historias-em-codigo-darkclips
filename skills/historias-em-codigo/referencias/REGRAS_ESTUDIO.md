# Regras do Estúdio — Padrão Validado (v4)

Estas regras consolidam todos os ajustes de direção de arte, câmera, performance no Windows e integração com a plataforma **Dark Clip Studio**.

## 1. Ritmo e Decupagem
- **Planos de 1,2 a 2,0 segundos:** um short de 35–40 s deve ter **16 a 20 planos distintos**. Nunca segurar um mesmo enquadramento por 5–13 s.
- **Ação literal na tela (zero teatro de mãos vazias):** toda frase do roteiro deve ter correspondência visual concreta (pena assinando, aperto de mão, carta rejeitada, papel rasgando ao meio com pedaços voando, armas/escudos em batalha, mapa 3D).
- **Ângulos variados:** alternar plongée, contra-plongée, close-up, over-the-shoulder, plano lateral e plano geral.
- **Curvas contínuas (`MOVIMENTO.md`):** usar `pico`, `suave`, `freio`, `arr` e `geo` — nunca velocidade constante e nunca câmera parada.

## 2. Limpeza Visual (Zero Poluição)
- **NÃO usar palavras soltas / títulos grandes coloridos** (`titulo(...)`) na tela.
- **Permitido sobre personagens:** apenas `?` e `!` (`exclama(...)`).
- **Props 2D nas mãos:** usar símbolos visuais limpos (selo verde ✓, selo vermelho ✗, lacre de cera, carimbo ✗), sem palavras escritas.
- **Mapas, quadros e gráficos:** sempre integrados como **objetos 3D no Blender** (`pecas3.tela` em moldura/cavalete de madeira posicionado **atrás** do personagem), pintados na mesma paleta/traço da animação — nunca cartões 2D flutuando na frente da tela.
- **Silhueta exclusiva do protagonista:** cor de roupa única (nunca repetida em figurantes/inimigos) e chapéu/coroa distinto registrado em `bonecos.HAT` + `bonecos.YH` usando a chave `chapeu='...'`.

## 3. Pés Firmes no Chão e Zero Atravessamento
- **Câmera nivelada (`g = 0`):** nunca usar Dutch tilt (`g != 0`), pois inclina o eixo do `MatTela` em relação ao plano do chão e faz um pé afundar enquanto o outro flutua.
- **Sombras de contato sempre ativas (`pes='passo'`):** nunca usar `pes='fixo'`, pois `ator25.py` só desenha sombra de contato sob os sapatos quando `pes='passo'` (personagens parados com 1 ponto no caminho já ficam imóveis com `amp = 0`).
- **Profundidade natural (`frente = 0`):** manter o padrão do motor em `pinta(...)` e posicionar personagens com folga real atrás ou à frente de mesas (ex.: mesa em `y = 1.05`, profundidade `0.85` → personagens atrás em `y = 1.68`).
- **Pedras discretas no chão:** raio máximo `0.028` para não engolir sapatos.

## 4. Transições Diversificadas (`motor/monta_v3.py`)
- **Máximo 3 objetos 3D cruzando a lente** (`tronco`, `coluna`, `caixotes`, `barris`) em todo o vídeo — reservados apenas para grandes trocas de locação.
- **Demais cortes:** alternar entre `zoom_in` (zoom dinâmico de 6 quadros), `whip_pan` (chicotada lateral com motion blur horizontal) e `corte` (corte seco no tempo certo).

## 5. Performance no Windows & Compatibilidade
- **Blender `EEVEE=1`:** ~12× mais rápido que Cycles em placas GTX (~1,5 s/quadro vs ~21 s/quadro) com visual praticamente idêntico; usar `CUDA` + CPU (nunca `OPTIX` em GTX sem RT cores) se precisar de Cycles.
- **Todos os núcleos da CPU:** passar `os.cpu_count()` para `compoe.py` e `-threads 0` para o FFmpeg.
- **Whisper no Windows:** `voz.py` usa `device='cpu'` com `int8` por padrão e `av<16` no `requirements.txt`.

## 6. Voz no ElevenLabs
- Entregar o roteiro já marcado com tags de emoção entre colchetes para o **Eleven v3** (ex.: `[intrigued, fast-paced]`, `[sly, lowered voice]`, `[shouting, furious]`, `[triumphant]`).

## 7. Thumbnail Padronizada & Publicação Automática na Dark Clip Studio
- **Thumbnail (`motor/gerar_thumb.py`):** 1080×1920 vertical, frame limpo (sem legenda) com personagem centralizado em expressão forte e **100% do conteúdo dentro da zona segura 4:5 (`Y = 285..1635`, largura máx. `880 px`)** para não cortar nada no feed! Padrão: headline curta em 2 linhas na parte inferior segura (`Y = 1390` branca, `Y = 1525` degradê amarelo→laranja, livre da coroa/rosto e do ícone superior direito).
- **Publicação (`motor/publicar_darkclips.py`):** copia automaticamente `<slug>_final.mp4`, `<slug>_thumb.png`, `publicacao.md` (`## Título recomendado`, `## Alternativas`, `## Descrição`, `## Tags`) e `roteiro.txt` para `D:\Antigravity - DarkClips\projetos\<slug>\` (configurável via variável `DARKCLIPS_PROJETOS`), aparecendo instantaneamente em `http://localhost:4310`.
- **Limpeza:** sempre apagar pastas temporárias (`_prova`, `_rascunho*`, `_final*`, `cenas*`) após aprovação.
