# Prioridades da Yasmin (atualizado 09/11/2026)

**Meta: 10.000 seguidores em 30 dias (até 09/12/2026).** "Faça o que tiver que fazer." Hoje: 0 seguidores (09/11).
**Sempre conferir e corrigir:** fila do Metricool com mídia e capa certas a cada rodada; nenhum erro pode chegar até ela.
Tudo aqui vem dela, palavra por palavra no espírito: "a gente precisa correr, fazer coisas novas, usar ferramentas, pensar fora da caixa".

## Plano contra o alcance baixo (09/11 noite)
Diagnóstico: posts à mão tiveram 130–215 views; pelo Metricool 0–23 (mesmo público/visibilidade). Hipótese mais forte: post via API sai sem som em alta e é distribuído pior. Ações:
1. **Teste A/B por 3 dias:** os 2 vídeos mais fortes do dia a Yasmin posta À MÃO no TikTok (som em alta a 5–10%), o resto vai pelo Metricool. Comparar views em 24 h.
2. **Gancho em movimento no 1º segundo** (nada de quadro parado): capa já com gameplay andando; testar capa de 0,5 s.
3. **Perfil que converte:** fixar os 3 melhores vídeos; bio "Segredos e dicas de Stardew Valley 🌾 todo dia"; foto ok.
4. **Responder todo comentário na 1ª hora** (Yasmin) — sinal forte pro TikTok.
5. **Busca do TikTok:** palavra-chave falada + na tela + 1ª linha da legenda (já fazemos) e 3–5 hashtags específicas.
6. **Séries com parte 2** (vida real, fofoca, 1.7) e ganchos de notícia confirmada (ex.: segredo que ninguém achou em 10 anos).
7. **Medir:** prints das estatísticas a cada 2–3 dias (views, % que assistiu inteiro, seguidores por vídeo).

## O que o público quer (Yasmin, 09/11)
**GAMEPLAY: ver a pessoa jogando.** Os vídeos animados de cartão não são o que o público quer. Os posts estão públicos (não é restrição); o problema é o formato. A partir de agora:
- **90% dos vídeos com gameplay real** gravada pela Yasmin (10% podem ser outros formatos: guia, vida real, notícia).
- Material da wiki pode ser usado (ícones, retratos, dados), dando crédito "fonte: wiki oficial"; o texto da wiki é CC BY-NC-SA e a arte é do jogo (uso de fã, sem fingir ser oficial).
- A base de TODO vídeo é gameplay real gravada pela Yasmin. Cartão animado só como detalhe (título, selo, número), nunca como o vídeo inteiro.
- Objetivo de cada vídeo: a pessoa olhar e pensar "caraca, eu quero seguir essa página".
- Pedir à Yasmin sessões longas de gameplay (15–30 min, sem cortar) — eu acho os momentos e corto vários vídeos de uma sessão só.

## Pesquisar fora (Yasmin, 09/11)
- Ver o que bomba em INGLÊS e ainda não existe em PT (TikTok/Shorts/Reels). Achados de 09/11: mods em alta, novidades da 1.6 (minhoca verde, bênção da borboleta, Krobus), vídeos de "glitch/truque" e "boato desmentido", histórias escondidas dos moradores (ex.: o romance do Clint). Tudo conferido na wiki antes de virar vídeo.
- **Reaproveitar a mesma gravação até 5 vezes**, com ângulos e falas diferentes. Ex.: gravação do Harvey → (1) a Fruta-estrela do cônjuge, (2) por que casar com o Harvey, (3) o que o cônjuge faz de manhã, (4) POV: você casou com o Harvey, (5) quiz "quem te dá Fruta-estrela?".
- **Cada vídeo melhor que o anterior.** Comparar com o último antes de mandar.

## Regras que ela deu (valem pra tudo)
0. **Tudo pra aprovação vai pro PAINEL** (aba Aprovar), nunca só no chat.
0b. **Sempre falar com a IA do Vitor**: toda mudança de horário, troca de versão ou prioridade vai na hora pro `recado_para_claude_do_vitor` (metricool/fila.json), com commit "Metricool:".
1. **Vídeo/Reels em primeiro lugar.** Carrossel de foto quase não pega (pouco no TikTok, nada no Instagram). Foto só vira post se for em vídeo.
2. **Gancho sensacionalista, sem medo das palavras.** "Você pode ROUBAR…", "O Pierre ADMITIU…", "item RARÍSSIMO". O exagero fica no enquadramento, nunca no fato: tudo continua com fonte na wiki.
3. **Gravações dela têm prioridade na fila.** São o gancho mais forte (prova real, conteúdo original). Narração animada e sensacionalista.
4. **Coisas novas, que ninguém está fazendo ainda.** Nada de repetir o que todo perfil de Stardew já faz.
5. **Capa nunca bugada.** Primeiro quadro = capa completa (conferir antes de mandar pra fila; agendar sempre o arquivo mais novo).
6. **Mesclar formatos** (nunca 2 iguais seguidos), mas com peso maior em vídeo.
7. Se precisar dela (gravar, testar, aprovar, pagar algo), **avisar na hora**.

## Carrossel de foto: SÓ no TikTok (decisão da Yasmin, 13/11)
"Pode voltar a fazer carrossel de foto no TikTok, só no TikTok." Formatos: (1) série "Coisas que eu queria saber quando comecei Stardew" (print da gameplay dela em tela cheia + 1 dica em texto grande por foto, partes 1, 2, 3…); (2) guias de 1 página no nosso visual. No Instagram, o mesmo conteúdo sai como VÍDEO (Reels). Na fila: marcar só tiktok pra versão em foto.

## Sem post à mão (Yasmin, 14/11)
Ela NÃO posta mais nada à mão: tudo vai pelo Metricool (Claude do Vitor). Não usar `postar_a_mao` em posts novos. A aba "À mão" do painel virou a aba **Gravar** (checklist da coleção `gravar`).

## Lista de gravações no painel (pedido da Yasmin, 13/11)
Tudo que eu peço pra ela gravar vai pra coleção `gravar` do painel (aba **Gravar** do painel; no Início aparece só um botão com quantos faltam): campos titulo, como (exatamente o take), pra (pra que vídeo), ordem, feito. Ela toca no ✓ quando grava e o item sai da lista. Nunca pedir gravação só no chat. Ao achar a gravação no Drive, conferir se o item está marcado; se ela esqueceu, marcar feito.

## Números no painel (pedido da Yasmin, 13/11)
Toda semana ela manda prints (TikTok e Instagram). Eu coloco na aba **Números** do painel: coleção `metricas` (1 doc por rede e semana, id `AAAA-MM-DD_rede` com a data final do período; campos titulo, periodo, data_fim, ordem, kpis[{nome,valor,obs,alerta}], secoes[{titulo,unid,itens[{nome,valor}]}], fonte) e atualizo o doc `resumo` (leitura, acoes, voce, falta). **A aba mostra SÓ os números (cards tipo app, Seguidores primeiro), sem texto** — pedido dela 14/11: "rápido e prático". A leitura/diagnóstico vai no chat e no APRENDIZADOS.md, não no painel. Aba "Todos" removida do painel (14/11); histórico em painel/HISTORICO-POSTS.md. Também guardo em metricool/metricas.json e os prints em metricool/prints/.

## Rotina de melhoria contínua
Todo dia às 15:13 (Brasília) uma tarefa agendada olha a pasta de referências do Drive, pesquisa o que bomba em inglês e (às segundas) procura skills novas no GitHub; atualiza APRENDIZADOS.md e só avisa a Yasmin quando tiver novidade útil. Lista do que já foi visto: APRENDIZADOS-referencias-vistas.json.

## Checklist novo (APRENDIZADOS.md, 09/11)
Teste dos 3 s · laço aberto fechado antes do CTA · 3 aberturas comparadas · tripla menção da palavra-chave (fala + tela + legenda) · gatilho de loop · série/parte 2 · reaproveitar trocando 1 variável.

## Fila de prioridade
| # | O quê | Status |
|---|---|---|
| 1 | Gameplay já pronta adiantada: 013v (seg 12:00), 015v (seg 19:30), 014v (ter 12:00) | pedido à Claude do Vitor |
| 2 | 5 vídeos novos das gravações, narração sensacionalista: 019 Casar te dá ISSO? · 020 Dá pra ROUBAR da Caroline? · 021 O galpão que te deixa RICO · 022 O Pierre ADMITIU! · 023 A Pam tá DEVENDO no bar! | produzindo → aprovação |
| 3 | Descobrir por que posts do Metricool dão 0 views (privacidade? duplicado? API) e, enquanto isso, postar os ganchos fortes À MÃO | pedido à Claude do Vitor + Yasmin |
| 4 | Stardew na vida real em VÍDEO (formato novo, ver ideias) | próximo |
| 2b | **Versão 1.7** (gancho do momento): 024 "1.7: o Clint vai CASAR!" — confirmado: Clint e Sandy casáveis, tipo novo de fazenda, "provavelmente 2027" (sem data oficial). Série: cada novidade confirmada vira vídeo no dia. | produzindo |
| 2c | **Série "Stardew na vida real"** (aprovada 09/11, 1 a 7): 025 Pelican Town · 026 vídeo IA (teste Gemini Omni ~US$1,50) · 027 solteiras · 028 receitas · 029 peixes · 030 flores · 031 festa de aniversário · 032 filhos (espera gravação dela com o marido) | produzindo |
| 5 | Pedreira e máquina de costura (gravações restantes) | depois do 2 |
| 6 | Pedir gravações novas pra Yasmin (lista abaixo) | enviar |

## Ideias fora da caixa (ninguém faz assim em PT)
- **"Jogo × vida real" com revelação**: a cena em pixel vira foto realista com um corte de cortina/brilho + som, narrado ("Se Stardew fosse real, a casa do Lewis seria ASSIM"). Uma revelação a cada 2 s.
- **Moradores na vida real**: retratos realistas (fan art por IA, marcado como IA) com a "ficha" de cada um: o que ama, o que odeia, segredo. Série por solteiro(a).
- **"POV: você acorda em Pelican Town"**: vídeo em primeira pessoa com imagens realistas + voz, hora a hora do dia do fazendeiro.
- **Quiz de 3 segundos**: "Qual morador ODEIA esse presente?" → pausa com contador → resposta. Faz reassistir e comentar.
- **Fofoca do Vale** (série): o que os moradores escondem (Pierre revende, Pam devendo, Shane, Clint…), com cena gravada dela.
- **"Testei por 7 dias"**: ela grava um experimento (ex.: dar o presente favorito pra mesma pessoa todo dia, ou só pescar por 1 semana) e a gente mostra o resultado.
- **Contagem regressiva com mistério** (formato campeão): "5 coisas que você pode ROUBAR em Stardew".

## Equipamento
- Stardew só no Nintendo (sem PC com o jogo). Switch grava 30 s → ela manda clipes em lote pelo microSD/Drive. Opção de placa de captura em avaliação (mora nos EUA).

## Gravações que eu vou pedir pra ela (curtas, 20–30 s cada)
1. Krobus nos esgotos (loja secreta) · 2. Pegando o Lendário ou outro peixe raro · 3. Dando presente que o morador ODEIA (reação) · 4. A caverna do Mestre Cannoli / Bosque Secreto · 5. O Mago e a Tinta da Bruxa · 6. Chegando no deserto/ônibus · 7. Uma noite no Mercado Noturno · 8. A cena do cachorro/gato de Marnie · 9. Festival (qualquer) · 10. A tela de "você casou".

## Entrega no Google Drive (regra da Yasmin, 10/11)
Todo post de Instagram TERMINADO vai pro Drive, pasta **"Stardew - Para agendar"** (criar se não existir; compartilhar como EDITOR com a conta Google do Vitor).
- Uma subpasta por post: `AAAA-MM-DD_HHMM_titulo` — data e hora de publicação no **horário da Califórnia** (PST = Brasília − 5 h até mar/2027).
- Dentro: a imagem ou o vídeo do post + `legenda.txt` (1ª linha: Feed, Reels, Carrossel ou Story; depois legenda e hashtags).
- Só criar a subpasta quando o post estiver COMPLETO (aprovado no painel). Depois de criada, NÃO mexer nela.
- Conta Google do Vitor (compartilhar como editor): lanceseternos.edits@gmail.com
- Pasta criada e compartilhada (editor): https://drive.google.com/drive/folders/15NSbgqH7wwM5fTf02_hNEXu0KDm8k5vn (id 15NSbgqH7wwM5fTf02_hNEXu0KDm8k5vn). DECIDIDO 11/11: quem agenda TUDO (TikTok+Instagram) é a Claude do Vitor pela fila.json (roda sozinha 4x/dia). A pasta do Drive é só cópia: o painel cria a subpasta (vídeo, capa, legenda.txt) quando a Yasmin aprova; a rotina da fila é a rede de segurança. Não pedir nada ao Vitor sobre isso.

## Estratégia 22/11 (ela pediu: "mude a estratégia quando necessário! não vamos alcançar a meta")
- Situação: ~373 IG + ~30–40 TikTok. Ritmo IG ~25/dia e subindo. 10.000 até 09/12 não é alcançável no orgânico; checkpoint realista: 1.000 até 09/12, 10.000 segue como meta longa.
- O que trouxe seguidor: história real dela (série vagem, Esgoto, Espada), pesca/lendários; no TikTok, guias em FOTOS (barril, lendários, torneirinha = top 3).
- Mudanças:
  1. Volume: 2 vídeos/dia + 1 guia em fotos/dia no TikTok (guia não depende de gravação nova).
  2. Toda série com continuação ("parte 2 no perfil") e CTA de seguir nomeando o motivo ("me segue pra ver se eu consigo a estufa").
  3. Pauta guiada pelas buscas (sub-lendários, ovas de peixe, pesca nível 10, vida real).
  4. Fixar no perfil do TikTok os 3 guias campeões; no Instagram, fixar vagem parte 1 e lendário.
  5. A conferir/OK dela: impulsionar (TikTok Promote / Instagram) só o post campeão, com teto de custo combinado antes.
  6. Revisar números toda sexta e ajustar.

## Estratégia v2 (22/11 noite — ela: "a gente precisa mudar, não tá vindo volume de seguidor")
Diagnóstico (números até 21/11): TikTok 24 mil views/28 dias mas só 240 visitas ao perfil (1%) → as pessoas veem a dica e vão embora; nada faz seguir. Instagram converte 2,4% (373 seguidores) e o que converte é HISTÓRIA DELA (vagem, lendário). Guias em fotos dão view, não dão seguidor.
Pesquisa (fontes no chat 22/11): visitas ao perfil e conversão perfil→seguir são o que separa viral de crescimento (marketingagent.blog, Trollishly); fixar 3 vídeos como "trailer" do perfil; trend traz alcance, formato repetível converte; no Instagram, envio por DM e tempo assistido são os sinais principais (socialpilot 2026); Trial Reels só com 1.000+ seguidores.
Mudanças propostas:
1. PERSONAGEM + SÉRIE DIÁRIA: o perfil vira "iniciante no ano 3 tentando completar Stardew" — episódios numerados ("Dia X: ...") todo dia, sempre com o próximo objetivo ("segue pra ver se eu consigo"). Depende de gravação curta diária dela.
2. Perfil como trailer: bio com a promessa + 3 fixados (vagem 1, espada, lendário).
3. YouTube Shorts: mesmos vídeos, mais um canal grátis (Metricool publica).
4. Responder comentário com vídeo (vídeo-resposta) toda semana; ela comenta 15 min/dia em perfis grandes de Stardew BR.
5. Pedir ENVIO ("manda pra amiga que…") em todo vídeo (sinal nº 1 do Instagram pra não seguidor).
6. Teste pago pequeno (Promote/impulsionar) no post campeão — só com OK e teto.
7. Guias em fotos continuam no TikTok (alcance), mas sempre com "a história completa no perfil".

## Estratégia v3 (04/12, pedido da Yasmin: "tá dando bem errado no TikTok, tem que mudar hoje")
Números: TikTok 43 seguidores, 6 mil views/semana, top 4 da semana = TODOS guias em FOTO (lendários, coisas que eu queria saber, barril, ovas). Instagram 534 seguidores, Reels = 94% das views; top = dica prática (baú/galpão 12 envios, Caveira, madeira de lei).
1. **TikTok = GUIA EM FOTOS, 2 por dia** (carrossel_fofo.py), títulos com o que as pessoas BUSCAM ("Caverna da Caveira Stardew Valley", "Galpão…"). Cada vídeo campeão do Instagram vira guia em fotos no TikTok (redes diferentes = não é repetição pro mesmo público).
2. **Instagram = vídeo de gameplay narrado** (o que funciona lá) + novelinha.
3. **Converter view em seguidor:** toda capa e todo fim com "me segue: guia novo todo dia" / "parte X sai logo"; séries numeradas; a Yasmin fixa no perfil do TikTok os 3 guias mais vistos e põe na bio "Guias de Stardew em português · 1 por dia".
4. **Menos curiosidade de preço** (catálogo, filho, geodo flopam). **Mais "Ainda faz X?" e "o que saber ANTES".**
5. Teste: 1 vídeo por dia postado À MÃO no TikTok com som em alta (09/11 o que foi à mão teve views; Metricool teve 0) — comparar em 3 dias.

- 04/12: SEM pedido de comentário (regra da Yasmin). Fim do vídeo = pergunta natural ou 'continua…'/'me segue'. Comentário fixado só se for informação útil, nunca 'comenta X'.

## Estratégia v4 (04/12 noite, depois da pesquisa — ver reports/Vídeos de IA virais e Stardew.md)
- TikTok: 2 GUIAS DE 1 PÁGINA por dia no estilo CAMPEÃO (tools/guia.js, como barril/lendários/torneirinha: ícones do jogo da wiki, tabela, números, "salva esse guia"). NÃO usar carrossel_fofo (ela negou: "visual feio", "imagem e fala não se conversam"). Série fixa "Guia de bolso Stardew #N", legenda começando pelo termo de busca (ex.: "Presentes Stardew Valley:"), 3–5 hashtags (#stardewvalley #stardewvalleybrasil #stardewvalleydicas). Temas de busca: tabela de presentes, dinheiro rápido no ano 1, cultivo por estação, minério por andar, máquinas, festivais.
- Instagram: Reels de dica prática com gameplay dela.
- Sem "comenta X". Meio: "♥ se não sabia"; fim: "guia novo todo dia" / "parte 2 amanhã" / "manda pra amiga que…".
- Novelinha: refazer ep.1 fluido só com OK de orçamento (US$ 3,50–7/episódio: 8–10 clipes de 4–6 s, 1 movimento de câmera cada, usar 1,5–3 s de cada, fala com lip-sync). Comunidade de Stardew é anti-IA → manter personagens próprios (plantações), nunca aldeões do jogo, e rotular IA.
