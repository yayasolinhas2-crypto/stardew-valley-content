# Gera imagens realistas com o Gemini (modelo de imagem). Uso: python3 tools/gerar_imagem.py <pasta_saida> <arquivo_prompts.json>
# prompts.json = {"nome": "prompt", ...}. A chave do Gemini vem do proxy (Network secrets), nunca fica aqui.
import json,subprocess,base64,sys,os,time
out,pf=sys.argv[1],sys.argv[2];os.makedirs(out,exist_ok=True)
BASE=("Photorealistic vertical photograph, shot on a phone, real life, natural light, highly detailed, no cartoon, no pixel art. "
      "Any visible signs or text must be in Brazilian Portuguese. Do not include logos. Scene: ")
if os.environ.get('ESTILO')=='3d':   # novelinha (pedido 03/12): plantações com rostinho, estilo animação 3D, personagens próprios
  BASE=("Vertical 9:16 cinematic 3D animated movie still, cute stylized anthropomorphic vegetable and fruit characters with expressive faces, arms and legs, "
        "soft warm lighting, rich detailed cozy countryside farm setting, highly detailed, dramatic emotional storytelling. "
        "Original characters only, no existing brand or franchise characters, no humans' faces shown, no text, no logos, no watermark. Scene: ")
TMPR=os.path.join(os.environ.get('TMPDIR_IMG','/tmp/claude-0/-home-user-stardew-valley-content/031b379e-e6c2-5381-9391-d581f4ab0e5b/scratchpad'),'img_r.json')
for nome,p in json.load(open(pf)).items():
  dst=f'{out}/{nome}.jpg'
  if os.path.exists(dst): print(nome,'já existe');continue
  body={"contents":[{"parts":[{"text":BASE+p}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":"9:16"}}}
  for t in range(4):
    open(TMPR,'w').write(json.dumps(body))
    d=json.loads(subprocess.run(['curl','-sS','-H','x-goog-api-key: DUMMY','-H','Content-Type: application/json','-d','@'+TMPR,
      'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-image:generateContent'],capture_output=True,text=True).stdout)
    parts=[p for p in d.get('candidates',[{}])[0].get('content',{}).get('parts',[]) if 'inlineData' in p] if 'candidates' in d else []
    if parts:
      open(dst,'wb').write(base64.b64decode(parts[0]['inlineData']['data']));print(nome,'OK');break
    print(nome,'falhou:',json.dumps(d)[:200]);time.sleep(30)
