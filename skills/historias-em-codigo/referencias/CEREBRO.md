# Cérebro do Estúdio — memória que cresce a cada vídeo

Este arquivo é a memória viva da skill. Cada vídeo é feito em um chat separado, então **tudo o que um chat
aprende precisa ficar escrito aqui**, senão o próximo chat repete o mesmo erro.

- **No começo de todo vídeo:** leia este arquivo inteiro antes do roteiro. As lições valem como regra.
- **No fim de todo vídeo (passo 9 do SKILL.md):** acrescente o que aprendeu e publique no GitHub.
- Uma lição boa é curta, concreta e acionável: o que deu errado → o que fazer. Sem diário, sem elogio.
- Se uma lição nova contradiz uma antiga, **edite a antiga** (não deixe as duas).
- Pedido explícito do usuário vira lição na hora, com a frase dele resumida.

---

## Lições consolidadas

### Fluxo e conversa com o usuário
- Use **só esta skill** (repositório `qualsuachance/historias-em-codigo-darkclips`). Nunca puxar motor do
  Rick Clips, pastas `D:\Antigravity - DarkClips` ou outros projetos como base de código. (Papai Noel, 12/2026)
- Projetos novos vão em `C:\Users\<usuario>\Desktop\historias\<slug>\`.
- Temas sazonais (Natal, Ano Novo, histórias bíblicas) rendem bem perto da data. (Papai Noel, 12/2026)
- ElevenLabs gasta crédito: diga o custo, peça OK e gere **uma vez só**. Acelerar a voz (ex.: 1,2×) se faz
  depois no FFmpeg (`atempo`), sem gerar de novo. (Papai Noel, 12/2026)
- Siga os ✋ do SKILL.md à risca. Não pule a folha de prova nem mostre vídeo antes dela ser aprovada.

### Render (regra do usuário, vale para todo chat)
- **Sempre** `motor/render_acelerado.py`: 3D cena a cena, composição em **540×960** com todos os núcleos e
  upscale para 1080×1920 só no encode final. **Nunca** usar `historia.py final` nem compor em 1080 cheio
  — demora demais. (pedido do usuário, Papai Noel, 12/2026)
- Referência de tempo nesta máquina (GTX 1050): 46 cenas / 2290 quadros ≈ **138 min** (~2,2–2,8 s/quadro
  no 3D + ~0,5 s/quadro no 2D). Rode em segundo plano e escreva `publicacao.md` enquanto espera.
- Se a GPU cair (render ficando muito lento), reinicie o PC e retome: as cenas prontas ficam em `_final/`.

### Câmera e `medir`
- `historia.py medir` **quebra** quando um `treme` cobre todos os quadros do clipe. Use `treme` só em parte
  do clipe ou tire. (Papai Noel, 12/2026)
- Plano seguindo personagem pode passar de 15 px/quadro no `medir`; é aceitável se o fundo acompanha.
- Evite personagem muito perto da lente em plano aberto: o desfoque de profundidade (DOF) borra e parece
  erro. (Papai Noel, S45)
- Fundo distante como plano chapado aparece em plano longo/alto. Ponha volume (casas, torres) ou feche o
  enquadramento. (Papai Noel, S44)

### Cenário e arte
- Neve no chão: manchas pequenas (×0,55), achatadas (1,7 × 0,7) e com rotação aleatória; manchas grandes
  parecem tapete branco. (Papai Noel)
- Interiores precisam de **teto** visível (z ≈ 3,9) com vigas/luminária quando a câmera sobe. (Papai Noel)
- Corda: tubo com 4 pontos fazendo barriga (raio ~0,045) e nós a cada 3 m — linha reta parece arame.
- Fogueira: toras `cil` cruzadas + brasas emissivas, nunca disco chapado.
- Fumaça 2D: alfa ~0,24 e alta (z 4,5–4,7) para não cobrir rostos.
- Crianças vistas de lado (`r` 145/215) leem melhor do que de frente em grupo.
- Limite de `!`/`?` (2–3 no vídeo todo) é cobrado pelos críticos — use expressões no lugar.

### Agentes críticos
- **Confira cada apontamento** contra `som/tempo.json` e o código antes de aplicar. Ex.: um crítico disse
  que o bolo caía no quadro 2066, mas pelo tempo da frase era 2040 (dentro do plano certo). (Papai Noel)

### Voz e legenda
- Se o Whisper desalinhar as frases (legenda pulando), alinhe pelas palavras (`words.json`) em vez de
  confiar no agrupamento automático, e confira `som/legendas.tsv` antes da folha. (Papai Noel)

### Som (`historia.py som`)
- Música e efeitos são **normalizados por barramento** (música −22,5 LUFS, efeitos −20,5 LUFS). Baixar o
  ganho geral de um barramento **não muda nada**; mude o ganho relativo dos eventos dentro dele.
- Frases com menos de 8 dB de voz sobre o fundo são abafadas automaticamente; mire 9–16 dB.
- Ponha o acorde/arremate final da música **depois** da última frase, não por baixo dela.
- Resultado bom de referência: −14,00 LUFS, pico −1,6 dB. (Papai Noel)

### Thumbnail
- Os quadros limpos (sem legenda) ficam em `_final/k540/<CENA>/q<quadro>.jpg`. Os `d<quadro>.jpg` são
  **mapas de profundidade** (cinza), não use.
- Amplie o quadro para 1080×1920 (`ffmpeg -vf scale=1080:1920:flags=lanczos`) antes do `gerar_thumb.py`.
- Escolha o quadro do clímax com o protagonista grande e expressivo (ex.: Papai Noel pegando fogo com as
  crianças na frente).
- Tire a thumb **antes** de apagar `_final/`.

### Auditoria e publicação
- Folha de 36 quadros do MP4:
  `ffmpeg -i <slug>_final.mp4 -vf "fps=36/<duracao>,scale=180:320,tile=9x4" -frames:v 1 _auditoria.jpg`
- `publicar_darkclips.py` copia para `D:\Antigravity - DarkClips\projetos\<slug>\` (é o lugar que a
  plataforma lê). Publicar é ação externa: **pergunte antes**.
- Depois de publicar: apague `_final`, `_prova`, `_rascunho*`, `_patch*`, temporários de thumb e `__pycache__`.

---

## Diário de vídeos (1 linha por vídeo, mais novo em cima)

| Data | Slug | Duração / planos | O que funcionou | O que corrigir no próximo |
|---|---|---|---|---|
| 24/12/2026 | papai_noel_queimado (Dijon, 1951) | 76 s / 46 planos / 10 locações | tema sazonal; folha aprovada após 2 críticos; som −14 LUFS; render 540×960 em 138 min | fundo chapado em S44; crianças borradas pelo DOF em S45; `treme` quebrou o `medir` |
</content>
</invoke>
<invoke name="mcp__ccd_turn__update_plan">
<parameter name="advance">true