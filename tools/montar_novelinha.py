# Monta um episódio da Novelinha do Vale a partir dos clipes com fala (Gemini Omni) — corte seco no trecho falado,
# legenda grande (2-3 palavras por vez, fonte Nunito), título no começo, "Continua..." no fim, trilha baixinha e whoosh.
# Uso: python3 tools/montar_novelinha.py posts/092-novelinha-ep1-v2
# Lê <post>/novelinha.json: {"titulo":"A Pastinaca *ESQUECIDA*","serie":"Novelinha do Vale · ep. 1","trilha":"assets/trilhas/x.mp3",
#   "cenas":[{"clip":"clipes/01.mp4","ini":0.0,"fim":4.9,"fala":"Eu fui a primeira..."}], "fim":"Continua..."}
import json, os, sys, subprocess, html
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = 'file://' + os.path.join(RAIZ, 'assets/fonts/nunito-latin-900-normal.woff2')
def run(*a): subprocess.run(list(a), check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def pngs(itens, outdir):
    # itens: [(nome, html_corpo)] -> PNG 1080x1920 transparente
    css = f'''@font-face{{font-family:N;src:url({FONTE})}}html,body{{margin:0;background:transparent}}
    .c{{position:absolute;left:60px;right:150px;text-align:center;font-family:N;font-weight:900;color:#fff;-webkit-text-stroke:14px #111;paint-order:stroke fill;text-shadow:0 8px 0 rgba(0,0,0,.45);line-height:1.05}}
    .c em{{font-style:normal;color:#ffd84a}} .leg{{top:1230px;font-size:84px}} .tit{{top:330px;font-size:118px;text-transform:uppercase}}
    .serie{{position:absolute;left:60px;top:290px;font-family:N;font-weight:900;font-size:34px;color:#fff;background:#b8300f;padding:6px 16px;box-shadow:0 0 0 5px #5b2a0c}}
    .fim{{top:820px;font-size:110px}} .tarja{{top:560px;font-size:72px}} .ia{{position:absolute;left:60px;top:1440px;font-family:N;font-weight:900;font-size:26px;color:#fff;text-shadow:2px 2px 0 #000}}'''
    L = [{"html": f'<html><head><style>{css}</style></head><body><div style="width:1080px;height:1920px;position:relative">{corpo}</div></body></html>', "out": os.path.abspath(f'{outdir}/{nome}.png')} for nome, corpo in itens]
    json.dump(L, open(f'{outdir}/pngs.json', 'w'), ensure_ascii=False)
    run('node', os.path.join(RAIZ, 'tools/texto_png.js'), f'{outdir}/pngs.json')

def fmt(t):
    p = html.escape(t).split('*'); return ''.join(f'<em>{x}</em>' if i % 2 else x for i, x in enumerate(p))

def main(post):
    cfg = json.load(open(f'{post}/novelinha.json')); T = f'{post}/_tmp'; os.makedirs(T, exist_ok=True)
    segs = []; t = 0.0; itens = []; over = []
    for k, c in enumerate(cfg['cenas']):
        src = f"{post}/{c['clip']}"; a = max(0.0, c['ini']); b = min(dur(src), c['fim']); L = b - a
        out = f'{T}/s{k:02d}.mp4'
        run('ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.3f}', '-i', src, '-t', f'{L:.3f}',
            '-vf', 'scale=1080:1920:flags=lanczos,noise=alls=3:allf=t,fps=30,format=yuv420p', '-af', 'aresample=48000,aformat=channel_layouts=stereo',
            '-c:v', 'libx264', '-crf', '18', '-c:a', 'pcm_s16le', out)
        L = dur(out); segs.append(out)
        # legenda: fala em blocos de 2-3 palavras, distribuídos no trecho falado
        if c.get('fala'):
            w = c['fala'].split(); blocos = []; i = 0
            while i < len(w):
                n = 3 if len(w) - i > 4 else (len(w) - i if len(w) - i <= 3 else 2); blocos.append(' '.join(w[i:i + n])); i += n
            fa = max(0, c.get('fala_ini', c['ini']) - a); fb = min(L, c.get('fala_fim', c['fim']) - a)
            step = (fb - fa) / len(blocos)
            for j, bl in enumerate(blocos):
                nome = f'l{k:02d}_{j}'; itens.append((nome, f'<div class="c leg">{fmt(bl)}</div>'))
                over.append((nome, t + fa + j * step, t + fa + (j + 1) * step if j < len(blocos) - 1 else t + L))
        if c.get('tarja'):
            nome = f't{k:02d}'; itens.append((nome, f'<div class="c tarja">{fmt(c["tarja"])}</div>')); over.append((nome, t, t + 1.4))
        t += L
    itens += [('tit', f'<div class="serie">{html.escape(cfg["serie"])}</div><div class="c tit">{fmt(cfg["titulo"])}</div>'),
              ('fim', f'<div class="c fim">{fmt(cfg.get("fim", "Continua..."))}</div>'), ('ia', '<div class="ia">feito com IA · personagens originais</div>')]
    over += [('tit', 0, 1.8), ('fim', t - 1.6, t), ('ia', 0, t)]
    pngs(itens, T)
    open(f'{T}/lista.txt', 'w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
    run('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{T}/lista.txt', '-c', 'copy', f'{T}/base.mkv')
    ins = ['-i', f'{T}/base.mkv']; fc = ''; last = '[0:v]'
    for n, (nome, a, b) in enumerate(over):
        ins += ['-i', f'{T}/{nome}.png']; fc += f"{last}[{n+1}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{n}];"; last = f'[v{n}]'
    k = len(over) + 1; aud = '[0:a]volume=1.0[fa];'; mix = ['[fa]']
    if cfg.get('trilha'):
        ins += ['-stream_loop', '-1', '-i', os.path.join(RAIZ, cfg['trilha'])]; aud += f'[{k}:a]volume=0.10,atrim=0:{t:.3f}[tr];'; mix.append('[tr]'); k += 1
    cortes = []; acc = 0
    for s in segs[:-1]: acc += dur(s); cortes.append(acc)
    for c in cortes:
        ins += ['-i', os.path.join(RAIZ, 'assets/sfx/whoosh.wav')]; ms = int(max(0, c - 0.25) * 1000); aud += f'[{k}:a]volume=0.5,adelay={ms}|{ms}[w{k}];'; mix.append(f'[w{k}]'); k += 1
    aud += f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0,loudnorm=I=-14:TP=-1.5[a]"
    run('ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', fc + aud, '-map', last, '-map', '[a]', '-t', f'{t:.3f}',
        '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', f'{post}/video.mp4')
    run('ffmpeg', '-y', '-loglevel', 'error', '-ss', '0.4', '-i', f'{post}/video.mp4', '-frames:v', '1', '-q:v', '2', f'{post}/video-capa.jpg')
    print('OK', f'{post}/video.mp4', f'{t:.1f}s')

if __name__ == '__main__': main(sys.argv[1].rstrip('/'))
