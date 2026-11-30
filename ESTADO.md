# Estado atual (passagem de bastão entre chats) — atualizar no fim de cada dia

Atualizado: 16/11/2026 (11:50 Brasília, bom dia).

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
