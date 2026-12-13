def page(file, title, desc, body, current=""):
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h==current else ""}>{t}</a></li>' for h,t in [("quartos.html","Quartos"),("index.html#dia","Um dia aqui"),("index.html#reserva","Reservar")])
    open(file,"w").write(f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="og.png"><script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"Hotel da Serra","inLanguage":"pt-BR"}}</script>
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<script>document.documentElement.classList.add("js")</script><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css"><script src="main.js" defer></script></head>
<body><a class="skip" href="#conteudo">Ir para o conteúdo</a>
<header class="nav"><a class="brand" href="index.html">Hotel da Serra</a><nav aria-label="Principal"><ul>{nav}</ul></nav></header>
<main id="conteudo">{body}</main>
<footer><span>Hotel da Serra</span><span>Fotos, quartos, horários e contato são exemplos até o hotel confirmar os dados.</span></footer>
</body></html>''')

rooms=[("neblina","Quarto Neblina","Para duas pessoas, voltado para o vale.","2 pessoas",["Cama de casal","Janela para o nascer do sol","Chuveiro quente"],"#c3d2d4","#1d332b"),
 ("mirante","Suíte Mirante","Varanda para ver o sol descer atrás da serra.","2 a 3 pessoas",["Cama de casal e uma de solteiro","Varanda com rede","Frigobar"],"#f2b183","#2a2b30"),
 ("chale","Chalé Estrelas","Separado da casa principal, para família.","até 4 pessoas",["Dois ambientes","Cobertores extras","Área externa para olhar o céu"],"#1c2e45","#04090d")]

rows="".join(f'<li><a href="quartos.html#{i}"><h3>{n}</h3><span>{d}</span><span>{c}</span></a></li>' for i,n,d,c,_,_,_ in rooms)
chap=[("h1","A serra acorda <em>dentro da neblina.</em>","Hotel da Serra. Quartos para quem quer ver o dia inteiro passar pela janela."),
 ("h2","Meio-dia, o vale <em>aparece inteiro.</em>","A neblina sobe e dá para sair sem pressa: caminhada, rede, almoço."),
 ("h2","A tarde <em>muda de cor.</em>","A hora de ficar na varanda com um café na mão."),
 ("h2","De noite, <em>sobra céu.</em>","Longe das luzes da cidade, o casaco e as estrelas bastam.")]
chapters="".join(f'<div class="chapter{" on" if k==0 else ""}"><{t}>{h}</{t}><p>{p}</p>'+('<p><a class="btn" href="#reserva">Consultar datas</a></p>' if k in(0,3) else '')+'</div>' for k,(t,h,p) in enumerate(chap))
opts="".join(f'<option>{r[1]}</option>' for r in rooms)
page("index.html","Hotel da Serra: um dia inteiro na montanha","Hospedagem na serra: acorde com neblina, veja o pôr do sol da varanda e durma sob as estrelas.",f'''
<div class="day"><div class="stage"><canvas aria-hidden="true"></canvas>{chapters}
<span class="hint" aria-hidden="true">Role para passar o dia</span><span class="clock" aria-hidden="true">06:00</span></div></div>
<section class="pad"><h2>Três quartos, <em>três horas do dia.</em></h2><p class="lead">Escolha pela vista que você quer ter. Os preços são informados na consulta.</p><ul class="rooms">{rows}</ul></section>
<section class="pad dark" id="dia"><h2>Um dia aqui <em>não tem agenda.</em></h2><div class="hours">
<div><time>07:00</time><h3>Café com a neblina</h3><p>Mesa posta enquanto o vale ainda está branco.</p></div>
<div><time>10:00</time><h3>Pé na trilha</h3><p>Caminhada pelos arredores. Leve um calçado fechado.</p></div>
<div><time>19:00</time><h3>Jantar e casaco</h3><p>A temperatura cai e a conversa fica na mesa.</p></div></div></section>
<section class="pad book" id="reserva"><div><h2>Quando <em>você sobe?</em></h2><p class="lead">Preencha as datas e a mensagem para o hotel já sai pronta.</p></div>
<form><label>Chegada<input type="date" name="chegada" required></label><label>Saída<input type="date" name="saida" required></label>
<label>Quarto<select name="quarto">{opts}</select></label><label>Pessoas<input type="number" name="pessoas" min="1" max="4" value="2" required></label>
<p class="full"><button class="btn" type="submit">Montar mensagem</button></p><output class="full note" role="status"></output></form></section>''')

def art(sky,hill):
    return f'<svg viewBox="0 0 600 420" aria-hidden="true"><rect width="600" height="420" fill="{sky}"/><circle cx="440" cy="110" r="34" fill="#fff4de"/><path d="M0 270Q110 170 230 250T460 220T600 240V420H0Z" fill="{hill}" opacity=".45"/><path d="M0 330Q140 240 300 320T600 290V420H0Z" fill="{hill}"/></svg>'
blocks="".join(f'<article class="room" id="{i}">{art(s,h)}<div><h2>{n}</h2><p>{d} Capacidade: {c}.</p><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul><a class="btn" href="index.html#reserva">Consultar o {n}</a></div></article>' for i,n,d,c,l,s,h in rooms)
page("quartos.html","Quartos do Hotel da Serra","Quarto Neblina, Suíte Mirante e Chalé Estrelas: capacidade e o que cada um oferece.",f'<div class="head"><h1>Os quartos</h1><p class="lead">Ilustrações no lugar das fotos, por enquanto.</p></div>{blocks}',"quartos.html")
page("404.html","Página não encontrada no Hotel da Serra","O endereço não existe.",'<div class="lost"><h1>Você se perdeu <em>na neblina.</em></h1><p>Essa página não existe.</p><a class="btn" href="index.html">Voltar ao início</a></div>')
open("favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#14241f"/><path d="M0 24 11 12l7 8 5-5 9 9v8H0z" fill="#e9ecea"/></svg>')

open("robots.txt","w").write("User-agent: *\nAllow: /\n")
