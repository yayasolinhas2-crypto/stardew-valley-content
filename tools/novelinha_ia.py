# Novelinha do Vale: gera imagem (com referência dos personagens) e clipe animado com fala (Gemini Omni, Interactions API).
# Uso:
#   python3 tools/novelinha_ia.py img  <saida.jpg> "<prompt>" [ref1.jpg ref2.jpg ...]
#   python3 tools/novelinha_ia.py clip <imagem.jpg> <saida.mp4> "<ação/câmera>" ["<fala em pt-BR>"] ["<quem fala e como>"]
# A chave vem do proxy do ambiente (nunca fica aqui). Cada chamada é PAGA: só rodar com OK da Yasmin (teto combinado).
import json, base64, sys, subprocess, os
TMP = os.environ.get('TMPDIR_IMG', '/tmp')
ESTILO = ("Vertical 9:16 cinematic 3D animated movie still, Pixar-like, cute anthropomorphic vegetable and fruit characters with expressive faces, "
          "arms and legs, rich detailed cozy countryside farm world, warm cinematic lighting, shallow depth of field, highly detailed. "
          "Original characters only, no humans' faces, no text, no logos, no watermark. Keep the characters EXACTLY like the reference images. Scene: ")

def post(url, body):
    f = os.path.join(TMP, 'novelinha_req.json'); json.dump(body, open(f, 'w'))
    r = subprocess.run(['curl', '-sS', '-m', '590', '-H', 'x-goog-api-key: DUMMY', '-H', 'Content-Type: application/json', '-d', '@' + f, url], capture_output=True, text=True).stdout
    return json.loads(r)

def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()

def img(out, prompt, refs):
    parts = [{"inlineData": {"mimeType": "image/jpeg", "data": b64(r)}} for r in refs] + [{"text": ESTILO + prompt}]
    body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "9:16"}}}
    d = post('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-image:generateContent', body)
    for p in d.get('candidates', [{}])[0].get('content', {}).get('parts', []):
        if 'inlineData' in p:
            open(out, 'wb').write(base64.b64decode(p['inlineData']['data'])); print(out, 'OK'); return
    print('falhou', json.dumps(d)[:300])

def clip(image, out, acao, fala='', quem=''):
    txt = ("Animate this exact image into a vertical 9:16 video clip of about 5 seconds. Keep the same characters, faces and style. "
           "Lively, fluid motion, expressive acting, one smooth camera move. " + acao)
    if fala:
        txt += f' {quem} says in Brazilian Portuguese, with natural lip-sync and emotional telenovela acting: "{fala}". Only this line is spoken.'
    else:
        txt += ' No dialogue.'
    txt += ' No text, no subtitles, no music. Natural ambient sound effects only.'
    body = {"model": "gemini-omni-flash-preview", "input": [{"type": "image", "data": b64(image), "mime_type": "image/jpeg"}, {"type": "text", "text": txt}],
            "generation_config": {"video_config": {"task": "image_to_video"}}}
    d = post('https://generativelanguage.googleapis.com/v1beta/interactions', body)
    for st in d.get('steps', []):
        for c in st.get('content', []) or []:
            if c.get('type') == 'video':
                open(out, 'wb').write(base64.b64decode(c['data'])); print(out, 'OK', d.get('usage', {}).get('total_output_tokens')); return
    print('falhou', json.dumps(d)[:300])

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'img': img(sys.argv[2], sys.argv[3], sys.argv[4:])
    else: clip(*sys.argv[2:])
