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
<footer><span>Hotel da Serra</span><span>R. Cassiano Rodrigues, 28, Teixeira, PB · <a href="tel:+558334722387">(83) 3472-2387</a></span></footer>
</body></html>''')

rooms=[("ar","Apartamento com ar","Para quem prefere dormir com ar-condicionado.","Ar-condicionado",["Chuveiro quente","TV e frigobar","Wi-Fi"],"#c3d2d4","#1d332b"),
 ("sem-ar","Apartamento sem ar","Para quem quer aproveitar o frio da serra.","Clima da serra",["Chuveiro quente","TV","Wi-Fi"],"#f2b183","#2a2b30"),
 ("suite","Suíte","Para quem quer mais espaço.","Mais espaço",["Peça fotos e detalhes pelo telefone"],"#1c2e45","#04090d")]

rows="".join(f'<li><a href="quartos.html#{i}"><h3>{n}</h3><span>{d}</span><span>{c}</span></a></li>' for i,n,d,c,_,_,_ in rooms)
chap=[("h1","A serra acorda <em>dentro da neblina.</em>","Hotel da Serra, na Praça Cassiano Rodrigues, centro de Teixeira, Paraíba."),
 ("h2","Meio-dia <em>no alto do sertão.</em>","O hotel tem piscina e garagem, e a cidade começa na porta."),
 ("h2","A tarde <em>muda de cor.</em>","O sol baixa e a praça em frente ganha movimento."),
 ("h2","De noite, <em>faz frio na serra.</em>","Traga um agasalho e reserve o seu quarto antes de subir.")]
chapters="".join(f'<div class="chapter{" on" if k==0 else ""}"><{t}>{h}</{t}><p>{p}</p>'+('<p><a class="btn" href="#reserva">Consultar datas</a></p>' if k in(0,3) else '')+'</div>' for k,(t,h,p) in enumerate(chap))
opts="".join(f'<option>{r[1]}</option>' for r in rooms)
page("index.html","Hotel da Serra, em Teixeira, Paraíba","Hotel no centro de Teixeira (PB), com piscina, garagem, café da manhã e quartos com e sem ar-condicionado.",f'''
<div class="day"><div class="stage"><canvas aria-hidden="true"></canvas>{chapters}
<span class="hint" aria-hidden="true">Role para passar o dia</span><span class="clock" aria-hidden="true">06:00</span></div></div>
<section class="pad"><h2>Escolha <em>o seu quarto.</em></h2><p class="lead">Há quartos com e sem ar-condicionado. Valores e disponibilidade direto com o hotel: <a href="tel:+558334722387">(83) 3472-2387</a>. Quartos voltados para a praça podem ter barulho à noite.</p><ul class="rooms">{rows}</ul></section>
<section class="pad dark" id="dia"><h2>Um dia <em>em Teixeira.</em></h2><div class="hours">
<div><time>Manhã</time><h3>Café regional</h3><p>Tapioca, ovos e cuscuz, simples e bem feitos.</p></div>
<div><time>Tarde</time><h3>Pico do Jabre</h3><p>O ponto mais alto da Paraíba fica na vizinha Maturéia. Combine o passeio por conta própria.</p></div>
<div><time>Noite</time><h3>Praça na porta</h3><p>O hotel fica no centro, de frente para a praça Cassiano Rodrigues.</p></div></div></section>
<section class="pad book" id="reserva"><div><h2>Quando <em>você sobe?</em></h2><p class="lead">Preencha as datas para montar o pedido e ligue para <a href="tel:+558334722387">(83) 3472-2387</a>. Endereço: R. Cassiano Rodrigues, 28, Teixeira, PB, 58735-000. <a href="https://maps.app.goo.gl/FwcKUc5uiDS93aCB8">Ver no mapa</a>.</p></div>
<form><label>Chegada<input type="date" name="chegada" required></label><label>Saída<input type="date" name="saida" required></label>
<label>Quarto<select name="quarto">{opts}</select></label><label>Pessoas<input type="number" name="pessoas" min="1" max="4" value="2" required></label>
<p class="full"><button class="btn" type="submit">Montar mensagem</button></p><output class="full note" role="status"></output></form></section>''')

def art(sky,hill):
    return f'<svg viewBox="0 0 600 420" aria-hidden="true"><rect width="600" height="420" fill="{sky}"/><circle cx="440" cy="110" r="34" fill="#fff4de"/><path d="M0 270Q110 170 230 250T460 220T600 240V420H0Z" fill="{hill}" opacity=".45"/><path d="M0 330Q140 240 300 320T600 290V420H0Z" fill="{hill}"/></svg>'
blocks="".join(f'<article class="room" id="{i}">{art(s,h)}<div><h2>{n}</h2><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul><a class="btn" href="index.html#reserva">Consultar: {n}</a></div></article>' for i,n,d,c,l,s,h in rooms)
page("quartos.html","Quartos do Hotel da Serra","Quartos com e sem ar-condicionado e suítes no Hotel da Serra, em Teixeira.",f'<div class="head"><h1>Os quartos</h1><p class="lead">Ilustrações no lugar das fotos, por enquanto.</p></div>{blocks}',"quartos.html")
page("404.html","Página não encontrada no Hotel da Serra","O endereço não existe.",'<div class="lost"><h1>Você se perdeu <em>na neblina.</em></h1><p>Essa página não existe.</p><a class="btn" href="index.html">Voltar ao início</a></div>')
open("favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#14241f"/><path d="M0 24 11 12l7 8 5-5 9 9v8H0z" fill="#e9ecea"/></svg>')

open("robots.txt","w").write("User-agent: *\nAllow: /\n")
