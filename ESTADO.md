# Estado atual (passagem de bastão entre chats) — atualizar no fim de cada dia

Atualizado: 01/12/2026 (manhã Brasília).

## Quem / o quê
- Perfil @segredosdovalley (TikTok + Instagram), Stardew Valley em PT-BR. Meta: **10.000 seguidores até 09/12/2026**.
- Yasmin mora na Califórnia (PST = Brasília − 5 h). Joga no Switch 2; tem notebook Windows.
- Ler SEMPRE antes de agir: `CLAUDE.md`, `PERFIL.md` (gosto dela), `PRIORIDADES.md` (ordem e regras), `APRENDIZADOS.md` (o que funciona), `QUALIDADE.md`, `CALENDARIO.md`.

## Ferramentas
- Painel de aprovação: https://claude.ai/artifact/VcfHJ9URGoLjqq9kzcaCX9 (collection `posts`). Tudo pra aprovar vai pro painel, nunca só no chat. Seção "Agendamento no Metricool" (Início) lê a pasta do Drive "Stardew - Para agendar": status.txt (linha "Ultima execucao: AAAA-MM-DD HH:MM", linhas "ERRO <nome-da-subpasta>: <motivo>") e a subpasta "Agendados".
- Agendamento: Metricool do Vitor via a Claude dele (arquivo `metricool/fila.json` com `recado_para_claude_do_vitor`; resposta em `metricool/agendados.json`). Rodadas da Claude do Vitor: 08:41/12:41/17:41/22:41 BRT (às vezes falha — conferir).
- Gemini (voz Sulafat, imagem, vídeo Omni) na conta paga do Vitor; cota diária: TTS flash 100, pro 50 (divididas com o Vitor). Se der 429, usar o outro modelo ou esperar 05:00 BRT.
- ElevenLabs conectado (voz "yaya" = clone da Yasmin) — ela NÃO gostou; usar só Sulafat.
- Montadores: `tools/gameplay.py` (gameplay dela; `"estilo":"nativo"` = tela cheia, aprovado), `tools/vida_real.py` (jogo × vida real), `tools/video_ia.py` (vídeo IA), `tools/auditoria.py`, `tools/exportar_fila.py`.
- Gravações dela: pasta do Drive https://drive.google.com/drive/folders/1s03hdm7bwQFwLvH_fmWJ8iviBai2dpGc (catálogo em `gravacoes/CATALOGO.md`). Referências: https://drive.google.com/drive/folders/1TrVmAiokyeqNUQ3El77jJnivn3CtEl_I

## Rotinas automáticas (corrigido 11/11)
Erro de 10/11: as rotinas abriam chat novo SEM o repositório e não faziam nada (o "bom dia" e a montagem de 031/033/034/035 falharam). Agora disparam em 2 chats fixos que já têm o repositório:
- "Stardew Valley · bom dia + melhoria (chat do dia)" trig_01K2V8D4Uv1KsUMZEygTbtYj, 6:47 PST, no chat session_019zpqkZFfQZKhZX8KiqVa34.
- "Fila do Metricool + Drive (4x/dia)" trig_01JuBetktjCpd1vmPZF8nbBz, 08:07/12:07/17:07/22:07 BRT, no chat session_019zpqka7WYUMdRAR3G3Jkw9 (silenciosa).
- Antigas trig_01YbYmoCs56ZWREsPZkHiRWh e trig_011wFxqfPRbBto1aMxDXJGVQ desligadas. Não usar "chat novo a cada disparo": não tem repositório.
- Claude do Vitor RODA SOZINHA 4x/dia (08:41/12:41/17:41/22:41 BRT; confirmado por print do Vitor em 11/11). Rodada 'sem mudança' não gera commit, então falta de commit NÃO é falha. Ela não lê a pasta do Drive; status.txt é do PC do Vitor.

- "Stardew · pauta da gringa + anti-repetição (diária)" trig_013AkYWhJMKpEFVbBTQSrhdz, 10:23 PST, no chat do bom dia: confere repetidos, pesquisa o que bomba lá fora (com prova), produz 2 vídeos/dia. Pedido da Yasmin 11/11, foco na meta de 10 mil.

## Em andamento
- **29/12: PAUSA TOTAL a pedido da Yasmin** ("pause tudo sobre stardew valley… os conteúdos e todos os metricool"). Desliguei as 3 rotinas (bom dia trig_01K2V8D4Uv1KsUMZEygTbtYj, pauta trig_013AkYWhJMKpEFVbBTQSrhdz, fila Metricool trig_01JuBetktjCpd1vmPZF8nbBz; dá pra religar com enabled=true). Recado pro Vitor: não agendar nada. 100g–103g ficam no painel como aguardando. Não produzir nada até ela pedir.
- Bom dia 29/12 (ter): 16º dia sem post. 102g remarcado pra sex 01/01. Pendentes: 103g (hoje), 100g (qua), 101g (qui), 102g (sex). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 28/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 28/12 (seg): 15º dia sem post. 101g remarcado pra qui 31/12. Pendentes: 102g (hoje), 103g (ter), 100g (qua), 101g (qui). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 27/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 27/12 (dom): 14º dia sem post. 100g remarcado pra qua 30/12. Pendentes: 101g (hoje), 102g (seg), 103g (ter), 100g (qua). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 26/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 26/12 (sáb): 13º dia sem post. 103g remarcado pra ter 29/12. Pendentes: 100g (hoje), 101g (dom), 102g (seg), 103g (ter). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 25/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 25/12 (sex): 12º dia sem post. 102g remarcado pra seg 28/12. Pendentes: 103g (hoje), 100g (sáb), 101g (dom), 102g (seg). Pedidos prints. Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 24/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 24/12 (qui): 11º dia sem post. 101g remarcado pra dom 27/12. Pendentes: 102g (hoje), 103g (sex), 100g (sáb), 101g (dom). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 23/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 23/12 (qua): 10º dia sem post. 100g remarcado pra sáb 26/12. Pendentes: 101g (hoje), 102g (qui), 103g (sex), 100g (sáb). Yasmin sem responder desde 10/12. Sem gravação nova. Ferramenta do painel agora é mcp__claude-artifacts__db_* (ArtifactData saiu).
- Pauta 22/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 22/12 (ter): 9º dia sem post. 103g remarcado pra sex 25/12. Pendentes: 100g (hoje), 101g (qua), 102g (qui), 103g (sex). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 21/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 21/12 (seg): 8º dia sem post. 102g remarcado pra qui 24/12. Pendentes: 103g (hoje), 100g (ter), 101g (qua), 102g (qui). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 20/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 20/12 (dom): 7º dia sem post. 101g remarcado pra qua 23/12. Pendentes: 102g (hoje), 103g (seg), 100g (ter), 101g (qua). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 19/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 19/12 (sáb): 6º dia sem post. 100g remarcado pra ter 22/12. Pendentes: 101g (hoje), 102g (dom), 103g (seg), 100g (ter). Yasmin sem responder desde 10/12; prints não chegaram. Sem gravação nova.
- Pauta 18/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 18/12 (sex): 5º dia sem post. 103g remarcado pra seg 21/12. Pendentes: 100g (hoje), 101g (sáb), 102g (dom), 103g (seg). Pedidos os prints. Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 17/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 17/12 (qui): 4º dia sem post. 102g remarcado pra dom 20/12. Pendentes: 103g (hoje), 100g (sex), 101g (sáb), 102g (dom). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 16/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 16/12 (qua): 3º dia sem post. 101g remarcado pra sáb 19/12. Pendentes: 102g (hoje), 103g (qui), 100g (sex), 101g (sáb). Yasmin sem responder desde 10/12. Sem gravação nova.
- Pauta 15/12: NÃO produzi. 100g–103g sem aprovação, sem gravação nova.
- Bom dia 15/12 (ter): 2º dia sem post. 100g remarcado pra sex 18/12 (data passou). 101g (hoje)/102g/103g aguardando. Sem resposta da Yasmin desde 10/12; prints não chegaram. Sem gravação nova.
- Pauta 14/12: NÃO produzi. 100g–103g ainda sem aprovação, sem gravação nova.
- Bom dia 14/12 (seg): NADA agendado hoje (100g–103g sem aprovação desde 10–12/12). Pedi pra aprovar e postar 100g à mão. Prints não chegaram. Sem gravação nova. Fila do Vitor vazia.
- Pauta 13/12: NÃO produzi. 100g–103g (4 guias) sem aprovação e sem gravação nova; evitar acumular.
- Bom dia 13/12 (dom): hoje 096g 17:00 (agendado). Nada agendado depois: 100g–103g (seg–qui) aguardando aprovação; cobrei. Prints da semana não chegaram. Sem gravação nova.
- Pauta 12/12: sem gravação nova. Feito só p103g (fornalha: minério vira barra) qui 17/12 17:00, AGUARDANDO; 100g–102g ainda sem aprovação.
- Bom dia 12/12 (sáb): Vitor voltou (099g hoje, 096g dom agendados; 097g/098g à mão). Aguardando 100g/101g/102g (seg–qua). Prints da semana ainda não chegaram. Auditoria ok, sem gravação nova.
- Pauta 11/12: sem gravação nova. Feito só p102g (como casar, passo a passo) qua 16/12 17:00, AGUARDANDO; só 1 porque Vitor está parado e 100g/101g aguardam. Scratchpad mudou: painel recuperado via Artifact read (igual a painel/index.html).
- Bom dia 11/12 (sex): Vitor sem agendar desde 07/12 (fila 098g/099g/096g parada). Pedi pra Yasmin postar 098g à mão hoje (e 097g se não saiu) e avisar o Vitor. Pedidos os prints da semana (comparar novelinhas 092v/093v). 100g/101g aguardando. Sem gravação nova.
- Pauta 10/12: sem gravação nova. Feitos p100g (quanto custa cada animal) seg 14/12 17:00 e p101g (melhorar ferramenta) ter 15/12 17:00, AGUARDANDO.
- Bom dia 10/12: ela aprovou 096g–099g. 096g perdeu 09/12 → remarcado dom 13/12 17:00 (painel + fila). Fila pro Vitor: 097g (hoje), 098g, 099g, 096g. Hoje também p093v 19:30. Sem gravação nova. Rotinas ok. Sexta: pedir prints + comparar novelinhas.
- Pauta 09/12: NÃO produzi. 096g–099g (4 guias) ainda sem aprovação e sem gravação nova; evitar acumular (como em 27–29/11).
- Bom dia 09/12: hoje p086v (IG 12:00) e p092v novelinha (19:30). p096g (HOJE 17:00) ainda sem aprovação → se aprovar tarde, postar à mão. 097g–099g aguardando. Fila do Vitor vazia, sem gravação nova. Sexta 11/12: pedir prints e comparar novelinhas.
- Pauta 08/12: sem gravação nova. Feito p099g (planta 1 vez, colhe a estação toda; 12 plantações com dias da wiki) pra sáb 12/12 17:00, AGUARDANDO. Só 1 guia: 096g/097g/098g ainda sem aprovação.
- Bom dia 08/12: tudo agendado até qui 10/12; aguardando 096g/097g/098g. Sem gravação nova.
- Pauta 07/12: feito p098g (presente que cada solteiro ama, ícones dos itens), AGUARDANDO. guia_grade.py agora aceita ícone de item no cartão ('item'). Só 1 guia hoje porque 096g/097g ainda esperam aprovação.
- Bom dia 07/12 (seg): tudo agendado até qui 10/12 (085v trocado sem "comenta"; 094g/095g agendados). Aguardando: 096g, 097g. Skills GitHub: nada útil. Sem gravação nova. Créditos Gemini: ver com Vitor.
- Pauta 06/12: feitos p096g (máquinas) e p097g (mel por flor), AGUARDANDO. Sem gravação nova.
- Bom dia 06/12: Vitor agendou 091g/085v/086v/092v/093v. p085v refeito SEM "Comenta LAGO" (tirei a última cena, narração reaproveitada) e pedido de troca ao Vitor (substitui_metricool). CRÉDITOS DO GEMINI ACABARAM (402 prepayment depleted) → sem TTS nem vídeo IA até o Vitor recarregar. Guias (guia_grade.py) não dependem do Gemini.
- Fila 05/12 22h: Vitor voltou e agendou 091g, 085v, 086v, 092v, 093v (painel marcado). 087c/090g ficaram À MÃO (marquei postar_a_mao). p081v saiu no TikTok+IG (já publicado, 409). PENDENTE pra Pauta/Bom dia: o VÍDEO do p085v (ter 08/12 12:00, Metricool 455576631) ainda fala e mostra 'Comenta LAGO' (regra de 04/12). Refazer sem o CTA e pedir troca ao Vitor (substitui_metricool) até seg 07/12.
- Pauta 05/12: novo tools/guia_grade.py (guia de 1 página a partir de guia.json). Feitos p094g (festivais do inverno) e p095g (minério por andar), AGUARDANDO. Sem gravação nova.
- Bom dia 05/12 (sáb): Vitor sem agendar desde 03/12 (087c/090g pedidos à mão pra Yasmin; 091g, 085v, 086v, 092v, 093v na fila). Auditoria ok (consertei auditoria.py p/ pastas NNNg/NNNc). p092v tem 36,3 s (novela, aceito). Sem gravação nova.
- 05/12: novelinhas p092v (qua 09/12 19:30, aprovada, na fila) e p093v (qui 10/12 19:30, aguardando clique). Yasmin quer ESPERAR os números delas antes de investir mais em IA. Pedir prints na sexta 11/12 e comparar.
- 05/12: NOVELINHA v2 (p092v) pronta, AGUARDANDO (qua 09/12 19:30, substitui p084v negado). Personagens FALAM (Omni com fala pt-BR, boca sincronizada), 9 cenas cortadas no trecho falado, legenda em blocos, título e 'Continua...'. Ferramentas novas: tools/novelinha_ia.py (imagem com referência + clipe com fala) e tools/montar_novelinha.py. Custo estimado ~US$ 3,40 (teto US$ 7). Ela pediu SÓ 1 teste: não fazer ep. 2 sem OK. Painel: tirei vídeos já postados (065–080) por limite de 256 MB.
- 04/12 tarde: prints da semana chegaram (IG 534, TikTok 43). ESTRATÉGIA v3 em PRIORIDADES.md: TikTok = 2 guias em fotos/dia. Feitos p087c (Caveira), p088c (galpão), p089c (coisas que eu queria saber 4) pra sáb 05 09:00/15:00 e dom 06 09:00, AGUARDANDO.
- 04/12: NOVELINHA ep. 1 (p084v) pronto, AGUARDANDO (qua 09/12 19:30). Vídeo IA = Gemini Omni pela Interactions API (POST v1beta/interactions, model gemini-omni-flash-preview, input [image, text], generation_config.video_config.task=image_to_video; volta mp4 720x1280 5 s em base64 em steps[].content[].data; ~28.960 tokens de vídeo por clipe). Docs do Google bloqueados na rede (ai.google.dev). Custo do teste estimado US$ 1,10–1,70. gameplay.py ganhou cena 'vertical' e 'cta_top'.
- Pauta 04/12: sem gravação nova. Fiz p086v (8 espantalhos raros) pra qua 09/12 12:00, AGUARDANDO.
- Bom dia 04/12 (sex): auditoria ok, tudo agendado até ter 08/12 (085 aprovado e na fila). Pedi prints da semana. Sem gravação nova. Novelinha aguarda OK de custo.
- Pauta 03/12: Vitor agendou 074–083 (até seg 07/12). Sem gravação nova. Fiz p085v (Lago de Peixes / Salmão Híbrido) pra ter 08/12 12:00, AGUARDANDO.
- Bom dia 03/12: auditoria ok. 074–083 APROVADOS e na fila desde 03/12 madrugada, mas o Vitor ainda não agendou (1º sai sex 04 12:00 BRT) — pedi pra Yasmin avisar o Vitor. Novelinha (plantações com rostinho, estilo frutas de IA): ela escolheu; aguardando OK do custo (sugeri vídeo sem som + vozes grátis, ~US$ 2/ep., teto US$ 2). 1 imagem de teste gerada (posts/084).
- Pauta 02/12: sem gravação nova (sem episódio). Fiz p083v (pescas de outono do lote 1115: Salmão Híbrido × Sardinha × Achigã × Lixo) pra seg 07/12 12:00, AGUARDANDO. Ainda dá pra usar: pescas 1115 (outros ângulos), ED38 loja noturna, 1026 elevador, D4F7 lago de peixes.
- Bom dia 02/12: auditoria ok (068–073 agendados), sem gravação nova. 074–082 ainda AGUARDANDO (sex 04 a dom 06) — cobrei aprovação até 03/12.
- Bom dia 01/12: auditoria ok (065–073 sem problema), fila do Vitor ok (071–073 pedidos), rotinas ok, Drive sem gravação nova (6 arquivos do lote 1130 eram reenvios). Aguardando aprovação: 074–082.
- 01/12 (2ª rodada): ela pediu pra extrair TUDO das gravações. Fiz p074v–p082v (Festival de Gelo, lulas, Krobus) pra 04–06/12, AGUARDANDO. Cota do TTS flash acabou: usei NARR_MODELO=gemini-2.5-pro-preview-tts (fala mais devagar; no 076 tirei silêncio e usei velocidade 1.25). Tirei 049v–063v do painel (já postados). Ainda dá pra explorar: Feira (clipes 1109), pesca no píer/rio (1115), ED38 loja noturna, 1026 elevador da Caveira, D4F7 Lago de peixes.
- 01/12: Vitor agendou 065–070 (01 e 02/12), painel marcado 'agendado'. Ela subiu o lote 1130 (Festival de Gelo + festival das lulas) e disse que o Vitor mexe direto no Metricool. Produzi p073v loja do Festival de Gelo (qui 03/12 12:00), p071v pesca no gelo (17:00), p072v lula 119 cm (19:30) AGUARDANDO. Narração conferida (diferencas []). Série diária ainda sem 'Dia 1'. Não rodar gameplay.py em paralelo (pasta TMP compartilhada).
- 30/11: ela APROVOU 065–067 → pedidos ao Vitor pra ter 01/12. Pediu 'use os conteúdos e vídeos que você já tem e faça vídeos novos' → p068v galpão (qua 02/12 12:00), p069v Caverna da Caveira dicas (qua 17:00), p070v berçário/2ª reforma 65 mil + 100 madeira de lei (qua 19:30) AGUARDANDO.
- Bom dia 30/11 (seg): 2º dia SEM post (065–067 não aprovados). Remarquei os 3 pra ter 01/12 (12:00 p067v, 17:00 p065v, 19:30 p066c). Sem gravação e sem prints há 8 dias. Skills GitHub (seg): nada útil pro nicho.
- Pauta 29/11: nada novo (sem gravação; 065–067 ainda não aprovados). Não produzi.
- Bom dia 29/11 (dom): NADA saindo hoje (065–067 não aprovados). Remarquei p065v → seg 30/11 17:00 e p066c → seg 30/11 19:30 (p067v seg 12:00). Sem gravação nem prints há 1 semana.
- Pauta 28/11: nada novo (sem gravação, 065–067 sem aprovação). Não produzi.
- Bom dia 28/11 (sáb): último post agendado = hoje 17:00 (p064c). 065v/066c/067v ainda sem aprovação → domingo em risco. Sem gravação nem prints.
- Pauta 27/11: sem gravação e 3 posts ainda sem aprovação (065v/066c/067v) → não produzi pra não acumular. Material do lote 1122 esgotado.
- Bom dia 27/11 (sex): agendado até sáb 28/11 17:00. 065v/066c/067v aguardando ela (dom/seg). Sem gravação nova. Pedidos os prints da semana.
- Pauta 26/11: sem gravação → p067v '110 MIL ouros num CATÁLOGO?!' (seg 30/11 12:00) AGUARDANDO. Guia em fotos do dia NÃO feito de propósito: 065v/066c ainda sem aprovação, evitar acumular. Consertado tools/gameplay.py: legenda convertia 'cento e dez mil' em '10.000' (TROCA). Material do lote 1122 praticamente esgotado (sobra ED38 festa noturna e Caverna 3AF2).
- Bom dia 26/11: 061–064 agendados pelo Vitor (até sáb 28/11). p065v/p066c (dom 29/11) aguardando ela. Sem gravação nova (Dia 1 não chegou). Amanhã (sex) pedir prints.
- Pauta 25/11: 061–064 aprovados e pedidos ao Vitor. Sem gravação do Dia 1 → p065v Ovo Nulo do Krobus (dom 29/11 13:00) e p066c guia pisos da Robin (só TikTok, dom 29/11 17:00) AGUARDANDO. Material restante do lote 1122: itens absurdos do Carrinho (0500/253A), ED38 festa noturna, Caverna (3AF2/1026).
- Bom dia 25/11: agendado até qui 26/11 19:30. 061v–064c (sex/sáb) AGUARDANDO ela há 1–2 dias → lembrei. Sem gravação nova (Dia 1 não chegou), sem referência nova.
- Pauta 24/11: sem gravação do Dia 1 → p063v Linus/isca especial (sáb 28/11 13:00) e p064c guia níveis de pesca (só TikTok, sáb 28/11 17:00, visual fofo) AGUARDANDO. Painel bateu 256 MB: tirei 031v–042v (já postados). Material do lote 1122 restante: Ovo Nulo (1A50), piso da Robin (BA35/D4F7), itens absurdos do Carrinho (0500/253A), ED38 festa.
- Bom dia 24/11: tudo agendado até qui 26/11 19:30 (Vitor agendou 058–060; carrossel agora com música automática). p061v/p062c (sex 27/11) aguardando ela. Sem gravação nova (Dia 1 não chegou).
- Pauta 23/11: sem gravação do Dia 1 → fiz (b) p061v labirinto do Dia das Bruxas (sex 27/11 12:00) e (c) p062c guia Mercador do Deserto (só TikTok, sex 27/11 17:00) com VISUAL FOFO NOVO (tools/carrossel_fofo.py). AGUARDANDO. Série diária: Dia 1 ainda não chegou.
- Bom dia 23/11: auditoria ok. Agendado até qui 26/11 12:00 (055c/056v/057v pelo Vitor 22/11). p058v/p059c/p060v aprovados e na fila (aguardando Vitor). Sem gravação nova; série diária: Dia 1 ainda não gravado. Próximos: 'Dúvidas da 1.7' (perguntas+prova), guia fotos visual fofo, voto no próximo episódio.
- 22/11 noite: ESTRATÉGIA v2 aprovada (PRIORIDADES.md): série diária 'Dia N' com gravação diária dela (item 'Episódio do dia' na aba Gravar). Próximo episódio = Dia 1. Sem YouTube, sem pago. Rotina de pauta atualizada. 3 posts aguardando (p059c, p060v, p058v).
- 22/11: ESTRATÉGIA NOVA (PRIORIDADES.md "Estratégia 22/11"): +1 guia em fotos/dia no TikTok, séries com continuação, pauta pelas buscas, fixar campeões, impulsionamento só com OK. Rotina de pauta atualizada com isso.
- 22/11 noite: lote 1122 (26 takes). p058v ESPADA DA GALÁXIA no painel (qui 26/11 19:30, aguardando). Ela pediu: tirar 5–6 vídeos deste lote e ir subindo aos poucos. PLANO (produzir 2/dia na pauta, cada um com ângulo diferente):
  1. Labirinto do Dia das Bruxas (2CF2/5001/9F8E/2B31) → Abóbora Dourada no fim (conferir wiki Spirit's_Eve).
  2. Série Vagem parte 2: pacote "Conjunto Plantações de Primavera" com 3/4, falta a Vagem, "Recompensa: Estufa" (121C 4–11 s, 5F6D 27–29 s) = take s01!
  3. Linus e a isca especial (5885/E032: "Queria pedir desculpas…", "isca especial que faço") → Isca Selvagem (conferir wiki Linus/Wild_Bait).
  4. Krobus: Ovo Nulo 5.000 → galinha do vazio (1A50) (ângulo novo do 047).
  5. Robin: Piso Passarela de Pedra (Rec.) 200 — o piso que ela procurou (BA35) + Galpão 15.000 (D4F7).
  6. Carrinho Viajante: itens absurdos (Retrato do Harvey 30.000, Catálogo Retrô 110.000) (0500/56B8/D050/253A/4FBF/F4C6) — humor.
  7. Caverna da Caveira: bombas (3AF2/1026) — pouco material; usar como cena extra.
  Também ED38: festa à noite com Lewis (Dia das Bruxas?).
- 22/11 noite: Yasmin aprovou p055c/p056v/p057v (pedidos ao Vitor) e pediu MENOS ZOOM → gameplay.py enquadre "aberto" padrão (zoom_aberto 1.2; "enquadre":"fechado" volta ao antigo). 056v/057v refeitos e trocados no painel. 049–054 já agendados ficam como estão. Ela está gravando e vai subir no Drive.
- Pauta 22/11: sem gravação nova → reusei clipes com assunto novo: p057v "Quando o CARRINHO aparece?" (qua 25/11 19:30) e p056v "Madeira de lei TODO DIA" (qui 26/11 12:00) AGUARDANDO. + p055c aguardando. Fatos Traveling_Cart/Secret_Woods conferidos na wiki.
- Bom dia 22/11: Claude do Vitor AGENDOU p049v–p054v (23–25/11). Agenda coberta até qua 25/11 12:00; depois VAZIA. p055c sem decisão. Sem gravação nova; prints da semana não chegaram.
- Pauta 21/11: nada novo (sem gravação, p055c sem decisão, Vitor não rodou). Produção pausada.
- Bom dia 21/11 (sáb): nada mudou desde ontem (painel igual, Drive sem gravação, prints não chegaram). Claude do Vitor ainda NÃO agendou 049–054 (1º sai seg 23/11 12:00) → lembrei a Yasmin de novo. p055c sem decisão.
- Pauta 20/11: sem gravação nova e p055c ainda sem decisão → não produzi (evitar acumular carrossel sem vídeo). Próximo vídeo depende de take novo dela. Agenda: aprovado até qua 25/11 (falta o Vitor agendar 049–054).
- Bom dia 20/11 (sex): auditoria ok. Claude do Vitor NÃO rodou desde 16/11 → p049v–p054v (aprovados, 23–25/11) ainda não agendados; pedi pra Yasmin avisar o Vitor antes de seg 23/11 12:00. p055c aguardando ela. Pedidos os prints da semana. Sem gravação nova.
- Pauta 19/11: sem gravação nova → fiz p055c carrossel "Coisas que eu queria saber" parte 3 (só TikTok, qua 25/11 17:00) AGUARDANDO, com prints antigos. Arquivo gravacoes/bruto/casar com harvey e ganhar feuta estrela.mp4 está CORROMPIDO (moov atom not found) — não usar. Gringa: nada novo além do 1.7.
- Bom dia 19/11: auditoria sem problema. p049v–p054v APROVADOS (19/11) e pedidos no recado (fila.json); Claude do Vitor ainda não respondeu (posts são de 23–25/11, folga ok). Nenhuma gravação nova; ela disse que grava hoje ou amanhã. Amanhã (sex) pedir prints da semana.
- Pauta 18/11: p053v "Ainda VENDE GEODO?" (ter 24/11 17:00) e p054v "O museu te dá PRÊMIOS" (qua 25/11 12:00) AGUARDANDO. Agora 6 vídeos esperando ela (049–054). Gravações do lote 1115/1116 praticamente esgotadas (sobra 2H45 cidade) → sem take novo, pausar produção até chegar gravação.
- Bom dia 18/11: auditoria sem problema, agenda cheia até dom 22/11. p049v–p052v (23–24/11) ainda AGUARDANDO ela (versão 1, sem decisão). Nada novo no Drive (gravações/referências). Rotinas ok.
- Pauta 17/11: p052v "POV: casei com o MÉDICO" (Harvey, seg 23/11 19:30) e p051v "Faz carinho na GALINHA?" (ovo grande/maionese de ouro, ter 24/11 12:00) AGUARDANDO. Gringa: nada novo além do 1.7 (2027). Sem gravação nova. Takes não usados: 28Y4 geodos (ilegível), 1RWA museu, 2H45 cidade.
- Bom dia 17/11: auditoria sem problema; p044–p048 agendados pela Claude do Vitor (fila vazia). Rotinas ok. Nenhuma gravação nem referência nova no Drive desde 16/11. Pesquisa: só notícia do 1.7 (já anotada, sai em 2027). Agenda cheia até dom 22/11; seg 23/11 = p050v 12:00 + p049v 17:00 AGUARDANDO ela. Próximos buracos: 23/11 06:00/19:30 em diante.
- Pauta 16/11 (tarde): p049v "Essa estátua te dá uma Fruta-estrela" (Bosque Secreto, seg 23/11 17:00) e p050v "Escolheu a profissão ERRADA?" (Estátua da Incerteza, seg 23/11 12:00) AGUARDANDO. Nome PT da Sweet Gem Berry NÃO confirmado → vídeo não cita. Painel: tirei 012b/012c/027v–030v (já postados) pra caber nos 256 MB. Takes ainda não usados do lote 1116: 28Y4 geodos (resultado ilegível), 0ZZT Harvey, 1CXC animais. Esperando: s01 pacote do Centro, s09 Carpa no lago, final da vagem.
- Auditoria 16/11: nenhum problema. p042v/p043c agendados pela Claude do Vitor; p044–p048 APROVADOS por ela e pedidos (fila.json, 16/11 08:10 BRT). Agenda cheia até dom 22/11. Nenhuma gravação nova desde 16/11 06:05 UTC.
- 16/11 madrugada: lote 2 de gravações (catálogo 1116). Feitos p046v Carpa Mutante/resposta Davi (sáb 21/11 20:30), p047v segredos do Esgoto (dom 22/11 13:00), p048v Série Vagem parte 1 (sáb 21/11 13:00), AGUARDANDO. Falta ainda: take s01 (pacote do Centro, agora pra parte 2), s09 Carpa no lago, final da vagem.
- 16/11: lote de 20 gravações dela (catálogo em gravacoes/CATALOGO.md, códigos 1115). Feitos p044v "liberei o ESGOTO" (qui 19/11 19:30) e p045v "Tem peixe LENDÁRIO aqui?!" (sex 20/11 12:00), AGUARDANDO. Takes s01 (pacote do Centro) e s02 (estufa) estão marcados como feitos mas NÃO achei no Drive → perguntar. Novos takes na aba Gravar: s06 Esgoto/pesca, s07 Krobus. Carrinho sem vagem = material da parte 2 da série Vagem.
- Pauta 15/11: p042v "Divórcio custa 50 MIL?!" (ter 17/11 17:00, cena do Harvey) e p043c carrossel parte 2 (sex 20/11 17:00, só TikTok) AGUARDANDO. p041v/p041c AGENDADOS pela Claude do Vitor (15/11 13:56 BRT). gamesradar.com bloqueado na rede desta sessão.
- 15/11: p041v/p041c aprovados e pedidos à Claude do Vitor (fila.json, 15/11 02:45 BRT); a rodada das 08:41 NÃO respondeu ainda (sem commit). Conferir na rodada das 12:41/17:41; posts são pra qua 18/11. Consertado: tools/auditoria.py quebrava com carrossel de fotos (sem capa) — agora confere os JPEG; tirada a checagem antiga de "comenta" na legenda (ela aprova "Comenta PALAVRA" desde 11/11).
- Pauta 14/11: p041c (carrossel FOTOS TikTok, qua 18/11 17:00) e p041v (vídeo só Instagram, qua 18/11 12:00) no painel AGUARDANDO. Primeira parte da série "Coisas que eu queria saber quando comecei".
- 14/11: Yasmin AMOU a série "Esqueci de plantar a vagem e fiquei sem estufa no ano 3" → takes s01–s04 na aba Gravar (prioridade máxima). Montar a parte 1 assim que chegarem. Aba "À mão" virou "Gravar" (ela não posta mais à mão).
- Auditoria 14/11: nenhum problema. Claude do Vitor agendou 037–040 (13/11 22:41). Agenda cheia até 17/11; quarta 18/11 VAZIA e qui 19/11 só 12:00 → rotina de pauta (10:23 PST) deve produzir o carrossel "Coisas que eu queria saber" parte 1 + vídeos. Nenhuma gravação nova no Drive; checklist "Pra gravar" com 7 itens pendentes.
- 13/11 noite: Yasmin liberou CARROSSEL DE FOTO SÓ NO TIKTOK (regra em PRIORIDADES.md). Próximo: série "Coisas que eu queria saber quando comecei Stardew" parte 1 (prints das gravações dela + dica conferida na wiki), foto no TikTok e vídeo no Instagram. Painel ganhou o checklist "🎥 Pra gravar" (coleção `gravar`, 7 takes pedidos: pesca Esgoto, pesca píer leste, coleção de peixes, Robin/reforma, Gunther, presente ama/odeia, Krobus).
- Pauta 13/11: 039v "Você ainda NÃO tem o PORÃO?" (ter 17/11 19:30) e 040v "50 ouros viraram 216 fichas" (qui 19/11 12:00) no painel AGUARDANDO. 037v/038v APROVADOS por ela 13/11 15:28 → pedidos à Claude do Vitor (fila.json). Ideia do aniversário 8x descartada: p002 (sáb 14/11) já fala disso. Painel bateu o limite de 256 MB: tirei do painel os vídeos/fotos antigos (011b, 013v, 014v, 015v, 024v, 025v), continuam no git. Tirar mais quando precisar (posts já postados).
- 13/11: painel ganhou a aba **Números** (coleção `metricas`, regra em PRIORIDADES.md). Alimentar toda semana com os prints dela.
- NÚMEROS 13/11 (TikTok 06–12/11): 10,8 mil views, 671 curtidas, 103 compart., 13 coment., só 57 visitas ao perfil. Views caindo desde o pico de 09/11. Busca pede pesca/lendário e "como liberar o porão". Prints em metricool/prints/. Instagram (30 d): 2.914 views, 22 seguidores, Reels 26x mais que fotos, 68 visitas ao perfil. Falta: aba Conteúdo/Content (views por vídeo, pro A/B à mão × Metricool) e seguidores do TikTok.
- Auditoria 13/11: tudo ok até 17/11. Corrigido: alarme falso do p002 — campo `manter_no_metricool: true` no painel e tools/auditoria.py ignora esses. 037v e 038v (dom 15/11) ainda AGUARDANDO a Yasmin; se não aprovar até sáb, domingo fica com 2 buracos. Nenhuma gravação nova no Drive (pesca ainda não chegou).
- Pauta 12/11 (rotina 10:23 PST): 037v "A CUECA do Lewis vale 750 fichas" (dom 15/11 17:00) e 038v "Minério TODO DIA: a Pedreira" (dom 15/11 13:00) no painel como AGUARDANDO — preenchem os buracos de domingo. Gravações baixadas do Drive por curl (drive.usercontent.google.com/download?id=...&confirm=t, funciona sem conector). metricool/metricas.json está VAZIO: sem números não dá pra fechar o ciclo; pedir prints.
- Auditoria 12/11: painel = Metricool. Corrigido: p034v marcado "agendado" no painel (id 425585754). Aviso da auditoria "p002 negado mas agendado" é esperado (decisão dela). Drive: painel criou as subpastas 033/031/034/035 em 11/11 (entrega funcionando).
- Buracos na agenda: dom 15/11 13:00 e 17:00 (slots de p001v/p010 foram reaproveitados). A rotina de pauta (10:23 PST) produz 2 vídeos/dia pra preencher.
- HOJE 12/11 (BRT/PST): 12:00/07:00 p006v · 17:00/12:00 p023v · 19:30/14:30 p036v (Instagram pelo Metricool; TikTok À MÃO). Pedir print das views de p024v/p022n (A/B de 11/11).
- 12/11: p002 (6 presentes, sáb 14/11 09:00) fica agendado mesmo repetido — decisão da Yasmin ("deixa, vamos melhorar pros próximos"). Daqui pra frente a rotina diária de pauta barra repetição ANTES de agendar. p034v pedido como post novo à Claude do Vitor.
- 11/11: Yasmin vai gravar HOJE a pesca (Esgoto e/ou píer leste) pro vídeo-resposta "Pegou o lendário de primeira? Sorte ou truque?" (comentários de Davi e Klebson). Quando aparecer na pasta de gravações do Drive: baixar, montar com tools/gameplay.py e mandar pro painel (postar_a_mao, resposta a comentário). Fatos já conferidos: Carpa Mutante = Esgoto, qualquer estação, dificuldade 80, 1.000g; Peixe-Carmesim = fim do píer leste da praia, verão, pesca nível 5, dificuldade 95, 1.500g; lançar mais longe da margem aumenta a chance (wiki Fishing); 1 por save (exceto Isca de Desafio).
- Próxima pauta: 1.7 "maior atualização da história" (notícia Red Rocks, parte 2 do 024v). Precisa gravação/cena da Yasmin ou reusar gameplay.
- Série vida real: 025–030 agendados; 032 filhos espera gravação dela com o marido.
- Pendências dela: decidir com o Vitor Metricool próprio x upgrade; gravar: casa do Lewis (porão), atalhos, pesca, arroz no barril, começo de save, Clint, Sandy, pelúcia na cama.
