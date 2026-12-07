# Guia de 1 página no estilo CAMPEÃO do TikTok (barril/lendários/torneirinha): placa com título, grade de cartões com ícone do jogo,
# nome, texto curto e número em destaque. Uso: python3 tools/guia_grade.py posts/NNNg-tema  (lê <post>/guia.json, gera slides.html,
# renderiza com tools/guia.js e exporta slides/01.jpg — o TikTok recusa PNG).
# guia.json: {"titulo":"Os 8 espantalhos<br><em>raros</em>","fita":"texto da faixa","rodape":"fonte · wiki","colunas":4,
#   "destaque":"A MELHOR","cartoes":[{"icone":"Rarecrow_1","nome":"Nº 1","texto":"<b>Feira</b><br>de outono","num":"800 fichas","altura":176,"destaque":false}]}
import json, os, sys, subprocess
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def main(post):
    g = json.load(open(f'{post}/guia.json')); col = g.get('colunas', 4)
    head = open(os.path.join(RAIZ, 'posts/018-torneirinha/slides.html')).read().split('</style>')[0]
    head = head.replace('.tc.melhor:after{content:"A MELHOR"', '.tc.melhor:after{content:"%s"' % g.get('destaque', 'A MELHOR'))
    alt = {4: 420, 3: 430, 2: 440}.get(col, 420)
    extra = (f'.grade3{{grid-template-columns:repeat({col},1fr)}}.tc{{height:{g.get("altura_cartao", alt)}px}}'
             '.tc .tn{height:56px;font-family:Nun;font-weight:900;font-size:'+str(g.get('fonte_nome',36))+'px;line-height:1}.tc .nums b{font-size:28px}')
    h = ''
    for c in g['cartoes']:
        h += (f'<div class="tc {"melhor" if c.get("destaque") else ""}"><div class="arv"><img src="../../assets/icons/{c["icone"]}.png" style="height:{c.get("altura", 150)}px"></div>'
              f'<div class="tn">{c["nome"]}</div><div class="prod" style="height:{c.get("altura_texto", 84)}px;justify-content:center">'
              + (f'<img src="../../assets/icons/{c["item"]}.png" style="width:{c.get("item_tam",64)}px;height:{c.get("item_tam",64)}px;image-rendering:pixelated">' if c.get('item') else '')
              + f'<span style="font-size:{c.get("fonte", 22)}px;text-align:center;{"" if c.get("item") else "width:100%"}">{c["texto"]}</span></div>'
              f'<div class="nums"><b class="g">{c["num"]}</b></div></div>')
    html = head + f'''</style><style>{extra}</style></head><body>
<section class="pg cen-campo" id="s1">
 <div class="textura"></div><div class="sol" style="left:840px;top:40px"></div>
 <div class="nuvem" style="left:70px;top:80px;width:120px"></div><div class="nuvem" style="left:450px;top:60px;width:90px"></div>
 <div class="arvores"></div><div class="grama"></div><div class="cerca" style="top:1660px"></div>
 <div class="placa" style="top:178px"><h1>{g["titulo"]}</h1><div class="fita">{g["fita"]}</div></div>
 <div class="selo" style="left:800px;top:128px;font-size:34px;z-index:5">salva<br>esse guia</div>
 <div class="grade3">{h}</div>
 <div class="rodape" style="top:1508px"><span class="sig">@segredosdovalley</span><span class="src">{g.get("rodape", "wiki")}</span></div>
<script>document.fonts.ready.then(()=>{{const pl=document.querySelector(".placa").getBoundingClientRect();document.querySelector(".grade3").style.setProperty("--y0",(pl.bottom+34)+"px")}})</script></section></body></html>'''
    open(f'{post}/slides.html', 'w').write(html)
    subprocess.run(['node', os.path.join(RAIZ, 'tools/guia.js'), post], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{post}/slides/01.png', '-q:v', '2', f'{post}/slides/01.jpg'], check=True)
if __name__ == '__main__': main(sys.argv[1].rstrip('/'))
