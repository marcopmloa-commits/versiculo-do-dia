# Regras de produção (leia antes de criar vídeos)

Aprendidas na revisão de 05/11/2026 do lote 015–024 (nota média ~7,4, veredito "postar com ajustes").

## Versículos
- **Fonte:** prints do app "Versículo do Dia" → copiar o texto **exatamente** como está.
  Quando o app não tem mais versículos: `https://bible-api.com/<livro>+<cap>:<v>?translation=almeida`.
  Essa "almeida" é a **Almeida Revisada (IBB)**, em domínio público. Não é a ARC/ACF; diga isso se perguntarem.
  NVI/NAA/NTLH/ARA têm direitos autorais: não use como fonte. Isso vale também para o texto de adesivos e imagens (ex.: o Ef 6:13 "permanecer inabaláveis" é ARA).
- **Ao citar outro versículo na reflexão, use a MESMA tradução (API) e a mesma pessoa verbal.** Erro anterior: Sl 46:2 citado como "não temeria… se transtornasse" (ARA, singular), quando a API diz "não temeremos, ainda que a terra se mude".
- Listas (ex.: peças da armadura, Ef 6:14-17) devem estar completas.
- **Erros conhecidos da API:** às vezes começa com letra minúscula (Is 41:10) ou tem erro de digitação ("estai" → "estais", Mt 11:28). Revise sempre.
- **Evite versículos com linguagem arcaica difícil de entender em voz alta** ("Não to mandei eu?", Js 1:9). Se o versículo for muito conhecido e tiver uma palavra antiga, explique a palavra na reflexão (ex.: "estribar = apoiar-se").
- Tire as aspas do próprio versículo (a legenda do post já coloca as aspas).

## Reflexões escritas por nós (fonte externa)
- **Tamanho:** 90–130 palavras, em 1 a 3 parágrafos (igual ao app).
- **Pronomes divinos em maiúscula:** Ele, Sua, dEle, nEle.
- **A reflexão tem de usar as palavras do versículo mostrado.** Não cite expressões de outra tradução. Erro anterior: o versículo dizia "esforça-te e tem bom ânimo" e a reflexão falava em "ser forte e corajoso".
- **Não enxerte outro versículo sem dizer de onde vem.** Erro anterior: "a Sua força se aperfeiçoa na fraqueza" (2 Co 12:9) dentro da reflexão de Isaías. Se citar, diga: "como os versículos seguintes explicam" ou "como Paulo escreve em…".
- **Contexto histórico preciso:** Jeremias 29 foi enviado aos *exilados de Judá na Babilônia*, não a "Israel". Confira autor, destinatário e situação antes de afirmar.
- **Variedade dentro do lote:** os vícios do lote anterior foram estes:
  - o contraste "não é X, mas Y": no máximo 3 por lote de 10;
  - "Portanto, devemos…" como fechamento: no máximo 2 por lote;
  - "Que possamos…": no máximo 2 por lote;
  - fechamento "podemos + verbo": no máximo 3 por lote; "em oração": no máximo 2;
  - frases repetidas entre reflexões ("não estamos sozinhos", "em cada passo"): cada frase-feita no máximo 1 vez por lote.
  - Alterne as aberturas no estilo do app ("Este/Esse versículo nos lembra / ensina / convida / mostra / orienta…", "A reflexão desse versículo nos leva a…", "A reflexão para este versículo nos remete…") e não repita a mesma abertura em seguida.
- Prefira explicar algo concreto do versículo (o costume do pastor, a lâmpada de óleo, a palavra no original, o versículo seguinte) em vez de frases genéricas.
- Português: "seja bom" (subjuntivo) depois de "não significa que"; "seja… seja"/"tanto… quanto"; dois-pontos antes de uma explicação.

## Hashtags
- Máximo de 5: `#versiculododia #biblia #fe` + 2 do tema.
- **Leia a hashtag sem acento antes de usar.** `#forca` (força) vira "forca", de enforcamento → use `#forcaemcristo`. Cheque também `#graca`, `#paz` e outras.

## Vídeo
- **Cores:** três paletas (azul, verde claro, rosa claro) revezando pelo número do vídeo; campo `"tema"` na entrada fixa uma. Arabescos discretos (floreio no topo, divisor, volutas, raminhos) sempre com o filtro `leve`; o estilo continua minimalista.
- **Voz: só Antonio, com +10% de velocidade e tom -12 Hz (opção B, escolhida pelo dono).** A `pt-BR-ThalitaMultilingualNeural` às vezes lê trechos em espanhol. Se quiser voz feminina, use a `pt-BR-FranciscaNeural`, que só fala português (teste antes).
- **Nada de esmaecer a partir do preto no começo:** o TikTok usa o 1º quadro como capa, e ela ficava escura. O 1º quadro precisa ser o arco nítido com o versículo.
- Revisão: antes de publicar um lote escrito por nós, peça a um agente independente para revisar (texto bíblico, contexto, repetição, português, hashtags).

## Formato música (aprovado pelo dono em 11/11/2026, vídeos 027 e 028)
- Só a **palavra grande** que muda no ritmo do canto + cruz e "Versículo Diário"; **sem frase embaixo**.
- Fundo: clipes do Pixabay ligados ao tema da letra (ex.: águia em "asas"), tom quente; confira o mosaico e troque clipes fora do clima (cidade, objetos aleatórios).
- Áudio em -14 LUFS (o `gerar_musica.py` já faz).
- **Tamanho ideal: ~45 s a 1min15.** O Suno costuma esticar letras com refrão repetido (a de "Asas" deu 2min40): use `"trechos"` para juntar partes (ex.: 1º verso + refrão + final) com transição de 2 s, cortando no fim de uma frase.
- Letra: intro com a referência, verso em 1ª pessoa, refrão com o versículo, final curto; estilo "trap gospel, 86 bpm, emotional piano, soft 808, male vocals, light autotune, brazilian portuguese".
- Legenda: versículo ou frase-gancho + chamada para comentar + "🎵 Título". **Não escrever "feito com Suno"** (pedido do dono, 16/11/2026).
- Texto bíblico: se a bible-api.com estiver fora, use `raw.githubusercontent.com/thiagobodruk/biblia/master/json/aa.json` (mesma Almeida Revisada IBB).
- **Confira a letra na tela** (`letra_na_tela` em `videos/NNN.json`) e quadros do final: o reconhecimento pode "inventar" um trecho com frases da dica (029: mostrou "fidelidade" onde cantava "Cada manhã"). Corrija com `"correcoes"` (palavra errada → certa) e `"substituir"` ([início, fim, "texto"]; texto vazio apaga, ex.: "oh oh oh").
- O Suno **ignora `[End]`** e inventa estrofes; conte sempre com o corte por `"trechos"`. Comece direto na voz (pule a introdução instrumental).
- Clipes: evite pessoas em close de corpo/pernas e cenas noturnas com carros; prefira paisagem, silhueta, objeto (xícara, Bíblia, janela).
- **Temas:** a música não precisa ser de um versículo. Pode ser **oração de gratidão** a Deus (acordar, fôlego, família, livramento, paz), sempre no mesmo estilo: 1ª pessoa, íntima, trap gospel. Sem versículo, use como `"referencia"` uma frase curta (ex.: "Obrigado, Senhor"), que aparece no começo e nas pausas. Letras sempre originais: nada de copiar frases de outros perfis.
- **Clipes reais, nada de IA** (o TikTok estava rotulando como IA): o `gerar_musica.py` só aceita clipes do Pixabay com id ≤ 185000 (enviados até o fim de 2023) e recusa etiquetas de IA/3D/animação e temas impróprios (cigarro, bebida, armas, celular). O clipe 253345 (janela com Bíblia e moinho) era "ai generated": não use.
- A música do Suno também é IA. Se o TikTok rotular por causa do áudio, o rótulo está correto: não tente esconder (é regra do TikTok sinalizar conteúdo de IA).
- **O vídeo começa na voz:** o primeiro trecho de `"trechos"` começa ~0,25 s antes da 1ª palavra cantada (transcreva a música inteira primeiro para achar). Nada de introdução só instrumental: não prende no TikTok.
- **Ritmo do vídeo:** o clipe de fundo troca a cada compasso da música (o `gerar_musica.py` mede o andamento; se o compasso for < 2,2 s, usa 2 compassos). Dá ~20–25 clipes por vídeo: coloque **12 ou mais buscas** variadas (o gerador alterna 1º, 2º... resultado de cada busca). Pode forçar com `"cena": 3.0`.
- **Letras que prendem:** começar pelo **refrão/gancho** (frase que fala com quem assiste: "Se você tá vendo isso…", "Três da manhã…"), temas de identificação (mãe que orou, choro escondido, livramento), refrão repetido no fim.
- **Buscas com "mãe/bebê/filho" trazem animais** (canguru, macaco, pato): use termos com pessoas ("woman holding baby", "mother daughter hug") e o campo `"evitar"` (palavras de etiqueta ou ids do Pixabay, ex.: `["kangaroo","monkey","49038"]`). Para achar o id de um clipe ruim, veja a miniatura dos arquivos em `producao/cache_clipes/`.
- Músicas baixadas pelo usesuno.com vieram em boa qualidade (192 kbps) e já começando na voz.

## Capa / thumbnail (aprendido com as visualizações do perfil em 12/11/2026)
- Capas com **frase inteira e nítida** ("ISAÍAS 40:31": 1.845 views; "BOA NOITE, SENHOR": 900) venceram as com palavra solta/borrada ("SE", "F…", "QUAN…": 0–132).
- Por isso o `gerar_musica.py` abre com a **frase-gancho inteira** (campo `"capa"`, ou a 1ª frase cantada) em até 3 linhas, nítida, com escurecimento atrás, durante o tempo em que ela é cantada; depois segue palavra por palavra. O 1º quadro (e o .jpg do site) é essa capa.
- A **1ª busca** de `"buscas"` vira o fundo da capa: escolha a imagem mais bonita e que combine (céu, luz, ou cena escura para temas de dor), sem objeto claro no meio do texto.

## Estilo no Suno: TRAP de verdade (o dono reclamou que estava "parecendo coral", 12/11/2026)
- **Não usar** no Style: gospel, worship, emotional, uplifting, strings, choir, piano ballad (puxam para louvor/coral).
- **Base:** `trap, 140 bpm, hard 808 bass, rolling hi-hats, snappy snare, dark melodic piano loop, male melodic rap, autotune, brazilian portuguese, christian lyrics, no choir`
  (variações: "melodic trap 130 bpm" para temas calmos; "lo-fi trap 120 bpm, guitar loop" para noite).
- **Exclude Styles:** `choir, gospel choir, worship, orchestra, strings, ballad, acoustic, church, hymn`. Style Influence alto (~70–80%).
- Marcações da letra: **[Hook]** e **[Rap Verse]** (em vez de [Refrão]/[Verso]).
- **Conferir clipes com a folha de contato:** `python3 producao/scripts/folha_clipes.py NNN-nome saida.png` mostra a miniatura e o id de cada clipe. Ids reprovados para sempre vão em `VETADOS` (no `gerar_musica.py`); só para um vídeo, em `"evitar"`.
- Downloads do usesuno.com às vezes vêm **quebrados** (ex.: "Paz de Deus" com 5 s / 119 KB): confira a duração antes de montar.

## Duração mínima: 1 minuto (pedido do dono, 13/11/2026)
- **Todo vídeo musical tem no mínimo 60 s.** Os 034–039 ficaram com 35–47 s porque (1) as letras tinham só 1 verso + refrão 2×, (2) cortei intro/final sem piso de duração e (3) os arquivos do usesuno.com vieram curtos (o de "Debaixo das Tuas Asas" terminou cortado no meio de uma palavra aos 60 s).
- **Estrutura de letra:** [Hook] → [Rap Verse] → [Hook] → [Rap Verse 2] → [Bridge] curta → [Hook] final (≈ 1min20–1min40 de música; vídeo final 1min05–1min20).
- Ao cortar: só tire o instrumental do começo; se o resultado ficar < 60 s, mantenha mais trechos com voz (não corte o final). Confira a duração do arquivo baixado antes de montar e avise o dono se vier curta ou cortada.
- **Estrofes inventadas pelo Suno ficam** (o dono gostou, 13/11/2026). Só corte o instrumental do começo e o final sem voz. A letra na tela segue o que foi cantado (confira com o reconhecimento).

## Visual dos clipes: estilo dos perfis grandes de trap gospel (pedido do dono, 13/11/2026)
- Referência: céu **laranja/vermelho saturado** sobre cidade, rodovia, ponte; **revoada de pássaros** no pôr do sol; **silhueta solitária** à noite (capuz, sentado no escuro, estrada vazia); café sendo servido no nascer do sol; pessoa na janela.
- O `gerar_musica.py` aplica a cor `GRADE` (saturação alta, sombras frias, luz laranja, contraste) em todos os clipes.
- Buscas boas: "birds flock sunset", "highway sunset traffic", "orange sky city skyline", "red sky clouds dramatic", "sunset sun red horizon", "bridge sunset", "city sunset timelapse", "man silhouette hoodie night", "man sitting alone dark", "lonely man road night", "coffee pouring sunrise", "woman window looking".
- **A 1ª busca é a capa:** use a mais impactante (céu em chamas). Evite céu azul de dia, campo verde, lago claro (fogem do estilo).
- Carros/trânsito agora são permitidos (rodovias no pôr do sol fazem parte do estilo).
- **Bebida e cigarro bloqueados** (pedido do dono): etiquetas de cigarro/vape/narguilé/maconha e de qualquer bebida alcoólica, bar, balada, brinde. Palavras curtas ("bar", "gin", "rum") são checadas como palavra inteira (`PROIBIDAS_PALAVRA`). O filtro é por etiqueta: **sempre confira a folha de contato**, porque nem todo clipe é etiquetado (ex.: 130513, mulher com garrafa, foi vetado à mão).
- **Filtro de cor** (`FILTRO_COR`): recusa cenas claras e azuladas; só passam cenas quentes (laranja/vermelho) ou noturnas escuras.
- `"capa_clipe": "id"` escolhe o clipe da capa (use um céu em chamas/silhueta forte). `"so_letra": true` + `"substituir"` com [início, fim, frase] de cada linha usa a letra escrita no lugar do reconhecimento (bom quando o trap/autotune confunde a transcrição).
- **Capa nunca repete** (pedido do dono, 14/11/2026): `producao/capas_usadas.txt` guarda o id do clipe usado como capa de cada vídeo (recuperado do histórico desde o 027). O `gerar_musica.py` pula clipes que já foram capa de outro vídeo, recusa `capa_clipe` repetido e registra a capa nova. Para capa de "bom dia", prefira cena com luz/sol (não névoa escura).
- **Não repetir cenas entre vídeos** (pedido do dono, 14/11/2026): `producao/clipes_usados.txt` guarda em quais vídeos cada clipe apareceu (recuperado do histórico). O `gerar_musica.py` escolhe primeiro clipes **inéditos** e só reaproveita se faltar (mostra "aviso" com os ids). Gere vídeos **um de cada vez** (não em paralelo), senão o registro não vê os clipes do vídeo anterior. Use buscas variadas e diferentes de um vídeo para o outro.
- **Zernio** (publicação automática no TikTok): chave salva no ambiente para o host zernio.com (o proxy injeta; nos scripts use `Authorization: Bearer proxy-injected`). API `https://zernio.com/api/v1`: `GET /accounts` (TikTok @versiculo.diario.26), `POST /media/presign` → PUT do mp4 → `POST /posts` com `tiktokSettings` (`privacy_level: PUBLIC_TO_EVERYONE`, `allow_comment/duet/stitch`, `content_preview_confirmed`, `express_consent_given`, `video_made_with_ai`). **Nunca publicar sem o dono pedir.**
- Buscas de "treino/academia" trazem close de corpo: prefira corrida em grupo, boxe com saco, futebol, escada na cidade; use `"evitar"`.
- **Texto na tela ~25% menor** (pedido do dono, 16/11/2026): palavra grande × 0,76 e frase de capa 104 px (`ESCALA` e `TAM_CAPA` no `gerar_musica.py`).
- **Antes de agendar/publicar pelo Zernio, conferir o que já está no perfil** (`GET /v1/analytics?platform=tiktok` lista os vídeos da conta, inclusive os postados à mão) e pular legendas que já existem. Em 16/11 o "Obrigado, Senhor" saiu duplicado e o "Do Lodo Na Rocha" foi cancelado a tempo: tinham sido postados à mão sem marcar "Já postei".

## Banco de clipes: Coverr (principal desde 16/11/2026) + Pixabay (reserva)
- Chave do Coverr salva no ambiente (host api.coverr.co, injetada pelo proxy). `GET /videos?query=…&urls=true`; o gerador só aceita clipes **não-IA**, com duração suficiente e cujo título/etiquetas tenham **2 palavras da busca**; ids ficam como `cv-XXXX` (cache `producao/cache_clipes/cv-XXXX.mp4`).
- O Pixabay entra no fim de cada busca, só se faltar clipe.
- **Sem crédito do Coverr na legenda** (pedido do dono, 16/11/2026).
- Buscas em inglês, curtas e concretas, com 2 palavras ("man praying", "family hug", "woman walking beach"). Limite grátis: 50 buscas/hora.

## Estilo de referência: @trapgospel07 (794 mil seguidores) — pedido do dono, 16/11/2026
- **Oração do dia com o dia da semana como gancho** ("Hoje é quarta-feira, 18 de novembro"): as capas "TERÇA", "QUINTA", "SEGUNDA" deles têm 500–750 mil views. Uma por dia, postada no próprio dia.
- Filmagem real com **cor quente de cinema** (`GRADE`), letras espaçadas (.24em), **cruz dourada** com brilho + nome do perfil.
- Trap gospel, voz masculina, oração em 1ª pessoa (agradecer, proteção, família, trabalho).
- Coverr também tem moda/praia: **sempre conferir a folha de contato** (ex.: cv-saDe0TN6BS vetado).
- **Letras: não falar de pagar contas/boletos** ("paguei as contas", "cada boleto pago" etc.) — pedido do dono, 17/11/2026. Na letra já gravada de "Ninguém Vê, Deus Vê" (056), a frase sai da tela.
- **Limite do Coverr grátis: 50 buscas/hora.** Cada vídeo usa ~12 buscas: monte no máximo 3–4 vídeos por hora, senão tudo cai no Pixabay (lixo). Se a folha de contato vier só com ids numéricos (Pixabay), espere a hora renovar.
- **Cor bem saturada** (pedido do dono, 18/11/2026): `GRADE` com saturação 1,85, pele quente, sombras azul-petróleo, sem escurecer; `FILTRO_COR` ligado (prefere cenas quentes/douradas/noite). Buscas devem puxar luz dourada: "golden hour", "sunset", "warm light".

## Ajustes pela análise do perfil (22/11/2026, aprovados pelo dono)
- Horários a partir de quinta 26/11: **5h** (oração do dia), **8h** e **20h** (BRT). O horário de 12h30 saiu, porque era o mais fraco.
- Letras começam pelo **refrão/frase forte** (a retenção cai entre os segundos 2 e 6).
- Usar mais versículos famosos (Is 40:31, Sl 91, Sl 46, Sl 23, Fp 4:13, Jr 29:11), com o versículo entre aspas no início da legenda.
- Pedir comentários: "Escreve AMÉM" / "Comenta..." no fim da letra e na legenda.
- Teste: algumas músicas marcadas como "versão curta" (30 a 45 s) são exceção à regra de 1 minuto.

## Texto na tela (23/11/2026, pedido do dono)
- Nunca mostrar "Ainda de Pé" nas pausas sem voz: a tela fica limpa.
- Estilo romântico/adoração: letra minimalista, **2 versos por vez** (config "versos"), sem a palavra grande.
- Vídeos fornecidos pelo dono: config "clipes_locais" (pasta producao/clipes_proprios). Manter a marca d'água do autor original.

## Clipes do TikTok enviados pelo dono (24/11/2026)
- O dono informou que os vídeos em producao/clipes_proprios estão liberados para uso e que não precisa de crédito na legenda.
- Praia com gente de biquíni nos clipes enviados pelo dono (nºs 9 e 19) está liberada, por serem cenas de praia (dono, 24/11). Os nºs 10 e 11 têm baixa resolução: só usar se faltar. Catálogo em producao/clipes_proprios.json.

## Suno: menos coral, voz mais grossa (24/11/2026, pedido do dono)
- Style: christian motivational trap, hard 808, punchy drums, dark piano, solo male rapper, deep baritone voice, low register, raspy, single lead vocal, dry vocals, no backing vocals, light autotune, brazilian portuguese, confident, 150 bpm
- Exclude: choir, gospel choir, backing vocals, harmonies, vocal layers, stacked vocals, female vocals, high pitched vocals, falsetto, orchestra, strings, ballad, hymn, worship
- Evitar a palavra "gospel" no Style (puxa coro). Usar [Hook - solo male vocal] na letra.

## Área segura do TikTok (24/11/2026, pedido do dono)
- Letra: no máximo até x=900 (os botões de perfil e curtir ficam à direita). Margens de 70 px à esquerda e 180 px à direita; verso que não cabe quebra em 2 linhas.
- Logo "Ainda de Pé": em y=270, abaixo da barra de busca do TikTok.
- Nada importante no rodapé (abaixo de y≈1540 fica a legenda do post).

## Horários a partir de 2/12/2026 (teste, aprovado pelo dono em 1/12)
- 3 por dia: **5h** (oração do dia), **16h** (melhor resultado em 24/11) e **20h** (BRT). Em UTC: 08:00, 19:00 e 23:00.
- Letras: batida mais rápida (~165 BPM), primeira linha = versículo famoso ou frase "Se você…", refrão curto só 2 vezes, versos longos e corridos, voz grave sem coral.

## Clipes de trânsito (3/12/2026, pedido do dono)
- Cenas de trânsito/estrada/cidade com carros: cor bem saturada (sufixo "!sat" em clipes_longos usa a GRADE original).
- Cada vídeo usa um estilo só de imagem (só trânsito, ou só pôr do sol/mar, etc.). Não misturar estilos no mesmo vídeo.
- O que se mistura é a sequência de POSTAGENS: alternar estilos entre um post e o seguinte (ex.: pôr do sol → trânsito → mar).

## Estilo novo (3/12/2026, pedido do dono, referência @alemdo.beat "Nada Vai Me Parar")
- Som: trap pop cristão motivacional, tom MAIOR, ~140 BPM, 808 bem grave, piano e pads brilhantes, voz masculina CANTADA (não rap), média-grave, sem coral, refrão de hino de vitória.
- Style: uplifting christian trap pop, anthemic, 140 bpm, major key, heavy 808 sub bass, punchy drums, bright piano, warm synth pads, male melodic vocals, mid-low voice, confident, motivational, victorious, catchy hook, polished loud mix, single lead vocal, no backing vocals, brazilian portuguese
- Exclude: choir, gospel choir, backing vocals, harmonies, stacked vocals, female vocals, falsetto, rap, dark, sad, melancholic, minor key, orchestra, ballad, hymn, lo-fi
- Letras: frases curtas, declarações de fé/vitória em 1ª pessoa, refrão marcante.
- Texto no vídeo: fonte Montserrat (semibold), 2 versos por vez.
- O Suno do dono NÃO tem o campo Exclude: colocar os "no ..." no fim do próprio Style (no choir, no backing vocals, no female vocals, no rap, no sad mood).

## Download das músicas (3/12/2026)
- O downloader do UseSuno foi descontinuado e o Suno bloqueia o áudio sem login (audio_url "forbidden", cdn1 403).
- Fluxo novo: o dono baixa o MP3 no Suno (menu … → Download → MP3) e manda o arquivo (anexo no chat ou Google Drive).
- Voz: a partir de 3/12 o dono quer voz mais grossa (deep baritone, low register) no estilo novo.
- ElevenLabs Music funciona: o dono manda o link público (elevenlabs.io/music/songs/ID) e o áudio é capturado da própria página (Playwright, script scratchpad/elcap.js: abre, clica Play e salva a resposta audio/mp4).
- ElevenLabs: tudo num campo só (descrição do estilo + "Sing these exact lyrics in Brazilian Portuguese:" + letra).
- Estilo preferido do dono (3/12): o do "Acalma o Mar" = calm uplifting Christian pop with soft trap beat, 120 BPM, major key, deep 808, soft bright piano, warm pads, solo deep baritone male voice, husky and warm, sung gently, peaceful hopeful mood. Usar como base das próximas.
- Pedir ao dono duração de ~2 min no ElevenLabs (o padrão saiu com 60 s).
- Duração no ElevenLabs: o dono escolhe 1 min 15 s (2 min gasta muito crédito). Letras curtas: refrão 4 linhas + verso 4 linhas + refrão + encerramento (~14 linhas).
- Texto maior (7/12): versos 68 px, primeira tela 80 px, mínimo 48 px antes de quebrar linha.
- Clipes do dono podem ser repetidos entre vídeos (dono, 7/12).
