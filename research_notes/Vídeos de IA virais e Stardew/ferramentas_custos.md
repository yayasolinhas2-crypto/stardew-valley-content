# Ferramentas e pipeline de vídeos virais de histórias animadas por IA (frutas, novelas estilo Pixar), 2025-2026: custos e comparação

> Notas de pesquisa (04/12/2026). Limitação importante: nesta sessão o WebFetch foi bloqueado para quase todos os domínios (ai.google.dev, kling.ai, support.google.com, blog.google, invideo.io, flashloop.app, letsdatascience.com). Os dados abaixo vêm dos trechos de busca (WebSearch), que citam essas páginas, mas **não consegui abrir as páginas oficiais de preço para conferir linha a linha**. Trate todo preço como "a conferir na página oficial antes de gastar". Preços em USD.

## 1. Modelos de vídeo: custo por segundo (API e planos de consumo) e áudio nativo/lip-sync

### Takeaway
Hoje (fim de 2026) as opções mais baratas **com áudio nativo** são o Veo 3.1 Lite (~US$0,05/s a 720p) e o Gemini Omni 1.2 Flash (~US$0,07/s a 720p, clipes de até 15 s). O Hailuo 2.3 Fast é o mais barato por segundo (~US$0,03/s), mas **sem áudio**. O Kling 3.0 com áudio custa ~US$0,13/s a 720p no oficial. A API do Sora 2 foi descontinuada em 24/09/2026. O teste anterior da criadora (US$0,30 a 0,50 por clipe de 5 s no Omni Flash) equivale a US$0,06 a 0,10/s, o que bate com a tabela do Omni 1.0/1.1 (~US$0,10/s) e fica abaixo disso após o corte para US$0,07/s.

### Cited Findings
**Google (Gemini API / AI Studio / Vertex)**
- Veo 3.1 Lite: anunciado como "o modelo de vídeo mais custo-efetivo" do Google, no tier pago da Gemini API e no AI Studio; custa "menos de 50% do Veo 3.1 Fast" — [Google blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-lite/)
- Tabela (mar/abr 2026): Veo 3.1 Lite US$0,05/s (720p) e US$0,08/s (1080p); Veo 3.1 Fast caiu de US$0,15/s para US$0,10/s (720p) e US$0,12/s (1080p) a partir de 07/04/2026 — [The Decoder](https://the-decoder.com/googles-veo-3-1-lite-cuts-video-generation-costs-by-more-than-half/); conflita com terceiros: WaveSpeed lista Lite a US$0,03/s (720p) e US$0,05/s (1080p) — [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-veo-3-pricing/); Atlas Cloud fala em US$0,03-0,04 sem áudio e US$0,05 com áudio a 720p — [Atlas Cloud](https://www.atlascloud.ai/blog/guides/veo-3.1-api-pricing)
- WaveSpeed afirma que a Gemini API sempre gera áudio nativo no Veo (então o preço "com áudio" é o que vale) — [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-veo-3-pricing/)
- Gemini Omni Flash (1.0): ~US$0,10/s a 720p, clipes de até 10 s (terceiros) — [eesel](https://www.eesel.ai/blog/gemini-omni-flash-pricing); [Segmind](https://www.segmind.com/models/gemini-omni-flash/pricing)
- Omni 1.1 Flash: US$0,03/s (360p), US$0,10 (720p), US$0,15 (1080p), US$0,30 (4K) — blog de terceiro — [Apidog](https://apidog.com/blog/gemini-omni-1-1-flash-pricing/)
- Omni 1.2 Flash (05/11/2026): corte de 30% para US$0,07/s a 720p; clipes de até 15 s; um clipe de 10 s a 720p cai de US$1,01 para US$0,70 — [FourWeekMBA](https://fourweekmba.com/ai-google-cuts-gemini-omni-video-price-30-to-0-07-a-second/); [Let's Data Science](https://letsdatascience.com/news/google-launches-gemini-omni-12-flash-with-15-second-video-ch-678ef595); [tokencost](https://tokencost.app/blog/gemini-omni-1-2-flash-pricing)
- Base da cobrança do Omni: US$17,50 por milhão de tokens de vídeo × 5.792 tokens/s ≈ US$0,10/s (1.1); US$12/M ≈ US$0,07/s (1.2). Parte dos números do 1.1 foi inferida por terceiros — [eesel](https://www.eesel.ai/blog/gemini-omni-1-1-flash-pricing)
- Omni Flash tem áudio nativo — [Coverr](https://coverr.co/blog/gemini-omni-flash-native-audio-video-ai-model-2026)

**Kling (Kuaishou)**
- Kling 3.0 oficial: sem áudio ~US$0,084/s (720p), US$0,112/s (1080p), US$0,42/s (4K); com áudio nativo ~US$0,126/s (720p) e US$0,168/s (1080p); Kling 3.0 Turbo com áudio US$0,112/s (720p) e US$0,14/s (1080p); 1 unidade = US$0,14 no pacote Standard de entrada — [Kling API docs](https://kling.ai/document-api/pricing/base/video.md) (via trecho de busca)
- Revendedores cobram mais: Novita US$0,168/s Standard sem áudio, US$0,252/s com áudio; Pro US$0,224/0,336 — [Novita](https://blogs.novita.ai/kling-v3-0-on-novita/); Krea US$0,1764/s Standard sem áudio — [Krea](https://www.krea.ai/blog/kling-3-0-api-access-guide-pricing-code-examples-for-multi-shot-ai-video); Atlas lista Kling 3.0 a partir de US$0,071/s — [Atlas Cloud](https://www.atlascloud.ai/pt/blog/guides/video-lipsync-wan-kling-veo)
- Kling 3.0 Native Audio cria cenas de diálogo com fala sincronizada e atuação facial; a ferramenta Lip Sync separada aceita áudio enviado ou TTS embutido, até 60 s — [Kling (pt)](https://kling.ai/pt/blog/best-lip-sync-video-ai)

**MiniMax / Hailuo**
- Oficial: Hailuo-2.3-Fast US$0,19 por vídeo de 6 s a 768p; Hailuo-2.3 e Hailuo-02 US$0,28 pelo mesmo clipe — [MiniMax pricing](https://platform.minimax.io/docs/guides/pricing-payg)
- Hailuo 2.3/02 agora estão em "Legacy"; MiniMax-H3 e H3-Max custam US$0,08/s a 768p (≈US$0,48 por 6 s, cálculo meu) — [MiniMax pricing paygo](https://platform.minimax.io/docs/guides/pricing-paygo)
- Revendedores: Krea US$0,27 e WaveSpeed US$0,23 por 6 s/768p (Hailuo-02) — [Krea](https://www.krea.ai/docs/api-reference/video/hailuo-02.md); [WaveSpeed](https://wavespeed.ai/models/minimax/hailuo-02/t2v-standard)

**OpenAI Sora 2**
- Preços oficiais de ~US$0,10/s (sora-2, 720p) a US$0,70/s (sora-2-pro, 1080p); a API foi programada para ser desligada em 24/09/2026 — [Atlas Cloud (cheapest API 2026)](https://www.atlascloud.ai/blog/cheapest-ai-video-generation-api-2026); [devtk](https://devtk.ai/en/blog/ai-video-generation-pricing-2026/)

**ByteDance Seedance (também dentro do CapCut/Dreamina)**
- Seedance cobra por milhão de tokens, não por segundo; revendedores convertem e divergem. Atlas: Seedance 2.0 Fast ~US$0,09/s; Pro ~US$0,247/s (outra página da Atlas: ~US$1,24 por clipe de 5 s) — [Atlas Cloud](https://www.atlascloud.ai/blog/cheapest-ai-video-generation-api-2026); [json2video](https://json2video.com/video-models/seedance-2.0/)
- Revendedores costumam marcar 2 a 3× sobre o oficial — [CometAPI](https://www.cometapi.com/ai-video-api-pricing/)
- Página de preços do Seedance 2.0 no Dreamina (CapCut) existe — [Dreamina](https://dreamina.capcut.com/seedance/seedance-2-0-pricing) (não consegui abrir os valores)

**Wan (Alibaba)**
- Wan 2.5 gera diálogo com lip-sync, efeitos e música numa passada; ≥8 idiomas — [MindStudio](https://www.mindstudio.ai/blog/what-is-wan-2-5-video-open-source); [getimg](https://getimg.ai/blog/wan-2-5-video-generation-ai-model-review)
- Licença aberta é disputada: um diz Apache 2.0, outro "open-ish" — [MindStudio](https://www.mindstudio.ai/blog/what-is-wan-2-5-video-open-source); [Phygital+](https://phygital.plus/ai-models/wan-2-5/)
- ~US$1,05 por clipe HD de 10 s via API; lip-sync às vezes cobra à parte — [Akool](https://akool.com/blog-posts/wan-2-5-cost-guide)

### Inferences
- Custo por clipe de 5 s (720p, com áudio, preço oficial reportado): Veo 3.1 Lite ≈ US$0,25; Omni 1.2 Flash ≈ US$0,35; Veo 3.1 Fast ≈ US$0,50; Kling 3.0 ≈ US$0,63 (Turbo ≈ US$0,56). Sem áudio: Hailuo 2.3 Fast ≈ US$0,16 (6 s = US$0,19).
- O teste anterior da criadora (Omni Flash a US$0,30-0,50/5 s) estava no preço antigo; com o 1.2 o mesmo clipe deve sair ~US$0,35, e o Veo 3.1 Lite pode baixar para ~US$0,25.
- Runway e Pika não apareceram em nenhuma fonte de 2026 como ferramenta usada nos vídeos de frutas; parecem fora do caminho mais barato.

### Gaps
- Não abri a página oficial ai.google.dev/pricing (domínio bloqueado): o preço exato atual de Veo 3.1 Lite/Fast e Omni 1.2 Flash precisa ser conferido.
- Runway (Gen-4/Aleph) e Pika: não pesquisei preço 2026; sem dados confiáveis aqui.
- Preço oficial do Seedance por segundo: fontes conflitam.

## 2. Consistência de personagem entre cenas

### Takeaway
O método dominante é: criar o elenco uma vez como imagem (folha de personagem) e alimentar cada clipe com essa imagem, via image-to-video (primeiro quadro) ou reference-to-video ("Ingredients" no Veo 3.1, até 3 imagens de referência).

### Cited Findings
- Veo 3.1 "Ingredients to Video" cria vídeo a partir de imagens de referência e mantém o personagem igual mesmo mudando o cenário; disponível no Flow, app Gemini, YouTube, Google Vids, Gemini API e Vertex — [Google blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)
- A atualização trouxe formato vertical nativo e upscaling 4K — [CineD](https://www.cined.com/google-veo-3-1-ingredients-to-video-update-adds-native-vertical-format-4k-upscaling-and-enhanced-character-consistency/)
- A API aceita até 3 imagens de referência; terceiros exigem URL HTTPS pública — [Magnific docs](https://docs.magnific.com/api-reference/reference-to-video/veo-3-1/overview)
- Fluxo sugerido: gerar as imagens "ingredientes" antes, com Nano Banana Pro no Gemini ou no Flow — [Google blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)
- Dica: 2 a 3 imagens com ângulos diferentes e o sujeito sem obstrução — [Atlas Cloud](https://www.atlascloud.ai/nl/blog/guides/how-to-use-veo-3-1-ingredients-to-video-transforming-static-photos-into-cinematic-ai-clips)
- Enviar a imagem real ao Veo funciona melhor que descrever: "o Veo respeita a referência mais que descrições longas" — [PC Tech Magazine](https://pctechmag.com/2026/04/nano-banana-2-veo-3-1-the-ultimate-ai-drama-workflow/)
- Guia de fruit stories: criar cada fruta uma vez e reutilizá-la em todos os episódios — [Picsart](https://picsart.com/blog/ai-fruit-stories-trend-tutorial/); manter o mesmo elenco para o público criar apego — [Dreamina](https://dreamina.capcut.com/ai-video/ai-fruit-love-island)

### Inferences
- Para baratear: gerar a folha de personagem uma vez (custo de imagem quase zero) e usar sempre image-to-video com o primeiro quadro fixo; isso reduz refações, que são o maior custo oculto.

### Gaps
- Não confirmei se o Omni Flash aceita múltiplas imagens de referência (a busca não trouxe nada). Start/end frame no Kling/Veo não foi verificado em fonte 2026.

## 3. Pipeline típico, número de clipes e custo por vídeo

### Takeaway
Roteiro (LLM) → imagem 9:16 de cada personagem (Nano Banana 2/GPT Image) → image-to-video com fala (Veo 3.1 ou similar) → montagem (CapCut ou editor). Um vídeo de 30 s usa ~4 clipes de 8 s (Veo) ou ~6 clipes de 5 s; com 1 refação por clipe, o custo fica ~US$3 no Veo 3.1 Lite e ~US$4 no Omni 1.2 Flash.

### Cited Findings
- Pipeline: imagem 9:16 com Nano Banana 2 ou GPT Image 2, depois animação de movimento e diálogo com image-to-video (HappyHorse ou Veo 3.1) — [Filmora](https://filmora.wondershare.com/video-editing-tips/fruit-drama-ai.html)
- Formato comum: clipes verticais 9:16 com entradas, pares e alertas de texto; cortes cinematográficos, reações, narração e "eliminações" — [Kapwing](https://www.kapwing.com/kai/create/ai-fruit-love-island-video-generator); [Dreamina](https://dreamina.capcut.com/ai-video/ai-fruit-love-island)
- Os episódios de sucesso de novembro analisados não usavam template do CapCut: criadores escolhem personagens, geram planos e montam (fonte secundária) — [Atlas Cloud (it)](https://www.atlascloud.ai/it/blog/tips/ai-fruit-drama)
- Um drama de duas frutas custou 164 créditos em ~4 min de processamento numa plataforma (vendedor; créditos não convertidos em US$) — [Wireflow](https://www.wireflow.ai/blog/ai-fruit-videos)
- Imagem: Nano Banana original (2.5 Flash Image) US$0,039 a 1K (oficial, via revendedor); Nano Banana 2 estimado em ~US$0,05 a 0,067 por imagem 1K (fontes conflitam, não oficial) — [laozhang blog](https://blog.laozhang.ai/en/posts/gemini-3-1-flash-image-preview); [developersdigest](https://www.developersdigest.tech/models/image-generation/google-gemini-api); Nano Banana 2 "até 40% mais barato na API" — [The Decoder](https://the-decoder.com/googles-nano-banana-2-brings-pro-level-image-generation-to-flash-speeds-at-up-to-40-lower-api-cost/)
- Voz: ElevenLabs Starter US$6/mês (US$1 no primeiro mês em promoção) com 30 mil créditos; clonagem de voz só do Starter para cima — [ElevenLabs pricing](https://elevenlabs.io/pricing); outra página lista US$5/mês — [ElevenLabs API pricing](https://elevenlabs.io/hi/pricing/api)

### Inferences (cálculo meu, a partir dos preços acima)
| Pipeline (30 s, 720p) | Geração "limpa" | Com 1 refação/clipe (×2) |
|---|---|---|
| Veo 3.1 Lite com áudio (US$0,05/s) | US$1,50 | ~US$3,00 |
| Omni 1.2 Flash com áudio (US$0,07/s) | US$2,10 | ~US$4,20 |
| Veo 3.1 Fast (US$0,10/s) | US$3,00 | ~US$6,00 |
| Kling 3.0 com áudio (US$0,126/s) | US$3,78 | ~US$7,56 |
| Hailuo 2.3 Fast sem áudio (US$0,19/6 s) + voz ElevenLabs | ~US$0,95 + voz | ~US$1,90 + voz |
- Imagens do elenco: 3 a 5 personagens × ~US$0,04-0,07 ≈ US$0,20-0,35, gasto uma vez e reaproveitado.
- Vídeo de 60 s: dobrar os valores. A regra da Yasmin (20 a 35 s) mantém o custo perto de US$2-4 por vídeo com áudio nativo.
- Edição no CapCut grátis basta para cortes, legenda e música; o custo variável real está na geração.

### Gaps
- Nenhum criador publicou custo real por episódio de "Fruit Love Island" em fonte verificável; a taxa de refação (quantas tentativas por clipe) é estimativa minha.
- Não verifiquei o preço atual do CapCut Pro nem quanto o Seedance custa em créditos do CapCut/Dreamina.

## 4. Créditos grátis e planos de consumo

### Takeaway
O caminho de custo zero existe mas é limitado: Google Flow dá 50 créditos/dia sem plano (só Veo 3.1 Lite/Fast/Quality); Kling dá 66 créditos/dia (~6 clipes Standard); Google AI Pro dá 1.000 créditos/mês no Flow. Meta Vibes era grátis no início de 2026 e estava em teste como app no Brasil.

### Cited Findings
- Flow sem plano: 50 créditos por dia, não acumulam, só para Veo 3.1 Lite, Fast e Quality; Google AI Pro: 1.000 créditos/mês no Flow, renovam no ciclo, não acumulam; versão antiga da página citava AI Plus com 200 créditos extras/mês — [Google Flow Help](https://support.google.com/flow/answer/16526234?hl=en) (via trecho de busca)
- Kling grátis: 66 créditos/dia que renovam a cada 24 h (~1.980/mês); clipe Standard ≈ 10 créditos, ou seja ~6 clipes/dia (blogs de terceiros) — [Marc Andrews](https://marcandrews.com/kling-ai-free-plan-2026-what-66-credits-buys/); [eesel](https://eesel.ai/blog/kling-ai-pricing)
- Hailuo grátis: fontes conflitam: "3 a 5 gerações por dia" vs. "teste de novo usuário com créditos que expiram em 3 dias" — [Dreamina](https://dreamina.capcut.com/ai-video/free-ai-video-generators-recurring-credits-vs-trials-2026); [Atlas Cloud](https://www.atlascloud.ai/es/blog/guides/hailuo-ai-free-credits)
- Meta Vibes: criar vídeo por texto, enviar elementos próprios ou remixar; grátis no início de 2026 com plano freemium previsto; em fev/2026 testado como app separado em países como México e Brasil — [Meta](https://about.fb.com/news/2025/09/introducing-vibes-ai-videos/); [Metricool](https://metricool.com/meta-vibes/)

### Inferences
- Com 50 créditos/dia no Flow, quanto isso rende depende do custo em créditos do Veo 3.1 Lite por clipe (não confirmado). Se o Lite custar ~10 créditos/clipe (preço comum no Flow para modos rápidos, não verificado), seriam ~5 clipes/dia: quase 1 vídeo de 30 s por dia de graça.
- Estratégia barata possível: protótipos e testes no Flow/Kling grátis; só os clipes finais pela API.
- Atenção: vídeos do Flow/app de consumo podem ter marca d'água visível (ou SynthID); o CLAUDE.md alerta que marca d'água de outro app derruba alcance no Instagram. Isso precisa ser conferido antes de adotar o plano grátis.

### Gaps
- Custo em créditos por clipe do Veo 3.1 Lite no Flow; marca d'água no tier grátis do Flow e do Kling; preço mensal atual do Google AI Pro no Brasil, Kling Standard e Hailuo: não confirmados nesta sessão.

## 5. Português (pt-BR): diálogo e lip-sync

### Takeaway
Não encontrei nenhum teste independente de lip-sync em português do Brasil comparando Veo, Omni, Kling ou Wan. Todos dizem suportar vários idiomas; a recomendação é testar o mesmo diálogo curto nos 2 candidatos mais baratos.

### Cited Findings
- Kling 3.0 Native Audio gera diálogo sincronizado; o Lip Sync separado aceita áudio próprio (ex.: voz pt-BR do ElevenLabs) ou TTS embutido — [Kling (pt)](https://kling.ai/pt/blog/best-lip-sync-video-ai); [Kling feature](https://kling.ai/pt/feature/lip-sync)
- Comparação geral (não de lip-sync): Kling tem ótimo equilíbrio preço/qualidade e física; Veo supera em luz, integração de áudio e acabamento — [Synthesia pt-BR](https://www.synthesia.io/pt-br/post/melhores-geradores-video-com-IA)
- Wan 2.5 processa prompts em pelo menos 8 idiomas com sincronia de áudio e vídeo — [MindStudio](https://www.mindstudio.ai/blog/what-is-wan-2-5-video-open-source)
- Ferramentas de dublagem/lip-sync específicas que anunciam português: Sync.so e Async (alegações de vendedor) — [Sync.so](https://ai.sync.so/look-like-speaking-portuguese); [Async](https://async.com/ai-translation-and-dubbing/portuguese-dubbing)

### Inferences
- Duas rotas para pt-BR: (a) áudio nativo do modelo (mais barato e "vivo", mas sotaque e voz variam de clipe para clipe, o que quebra a consistência da voz do personagem); (b) voz fixa por personagem no ElevenLabs + lip-sync (voz consistente, custo e passo extra). Para série com elenco fixo, (b) tende a soar mais profissional; para custo mínimo, (a).
- Fala curta por clipe (≤3 palavras/s, regra da Yasmin) ajuda o lip-sync em qualquer modelo.

### Gaps
- Nenhum benchmark de lip-sync em pt-BR encontrado; precisa de teste próprio (mesmo roteiro de 8 s em Veo 3.1 Lite e Omni 1.2 Flash, julgado por nativos).
