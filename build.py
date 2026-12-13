TEL='<a href="tel:+558334722387">(83) 3472-2387</a>'
MAPA="https://maps.app.goo.gl/FwcKUc5uiDS93aCB8"
END="R. Cassiano Rodrigues, 28, Teixeira, PB, 58735-000"
rooms=[("com-ar","Apartamento com ar","Para quem prefere dormir com ar-condicionado.",["Ar-condicionado","Chuveiro quente","TV, frigobar e Wi-Fi"]),
 ("sem-ar","Apartamento sem ar","Uma opção mais simples para a sua estadia.",["Chuveiro quente","TV e Wi-Fi"]),
 ("suite","Suíte","Para quem quer mais espaço.",["Peça fotos e detalhes por telefone"])]

def page(file,title,desc,body,current=""):
    nav="".join(f'<li><a href="{h}"{" aria-current=page" if h==current else ""}>{t}</a></li>' for h,t in [("quartos.html","Quartos"),("index.html#hotel","O hotel"),("index.html#reserva","Reservar")])
    open(file,"w").write(f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Hotel","name":"Hotel da Serra","telephone":"+55 83 3472-2387","address":{{"@type":"PostalAddress","streetAddress":"R. Cassiano Rodrigues, 28","addressLocality":"Teixeira","addressRegion":"PB","postalCode":"58735-000","addressCountry":"BR"}}}}</script>
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css"><script src="main.js" defer></script></head>
<body><a class="skip" href="#conteudo">Ir para o conteúdo</a>
<header class="nav"><a class="brand" href="index.html">Hotel da Serra</a><nav aria-label="Principal"><ul>{nav}</ul></nav></header>
<main id="conteudo">{body}</main>
<footer><span>Hotel da Serra · {END}</span><span>{TEL}</span></footer>
</body></html>''')

rows="".join(f'<li><a href="quartos.html#{i}"><h3>{n}</h3><span>{d}</span><span>Ver</span></a></li>' for i,n,d,_ in rooms)
opts="".join(f"<option>{r[1]}</option>" for r in rooms)
page("index.html","Hotel da Serra, no centro de Teixeira, Paraíba","Hotel no centro de Teixeira (PB), com café da manhã, piscina, garagem e quartos com e sem ar-condicionado.",f'''
<section class="hero"><div><h1>Seu lugar no centro de Teixeira.</h1><p>Hotel da Serra: café da manhã, garagem e a cidade logo na porta.</p>
<div class="actions"><a class="btn solid" href="#reserva">Consultar datas</a><a class="btn" href="{MAPA}">Como chegar</a></div></div>
<div class="arch"><img src="fachada.jpg" width="1500" height="1025" alt="Fachada do Hotel da Serra: prédio de quatro andares com azulejos azuis, cúpula dourada, sacadas, entrada com escada e rampas, e garagem ao lado" fetchpriority="high"></div></section>
<section class="pad"><h2>Escolha o seu quarto.</h2><p class="lead">Há quartos com e sem ar-condicionado. Valores e disponibilidade direto com o hotel: {TEL}.</p><ul class="rows">{rows}</ul></section>
<section class="pad blue" id="hotel"><h2>O que você encontra aqui.</h2><div class="four">
<div><h3>Café da manhã</h3><p>Simples e saboroso, com tapioca, ovos e cuscuz.</p></div>
<div><h3>Garagem</h3><p>Ao lado do prédio, na entrada sinalizada com HS Garagem.</p></div>
<div><h3>Piscina</h3><p>Para refrescar nos dias de sol.</p></div>
<div><h3>No centro</h3><p>Praça Cassiano Rodrigues, com a cidade a poucos passos.</p></div></div></section>
<section class="pad book" id="reserva"><div><h2>Quando você chega?</h2><p class="lead">Escolha as datas, monte o pedido e ligue para {TEL}.</p><p class="lead">{END}. <a href="{MAPA}">Ver no mapa</a>.</p></div>
<form><label>Chegada<input type="date" name="chegada" required></label><label>Saída<input type="date" name="saida" required></label>
<label>Quarto<select name="quarto">{opts}</select></label><label>Pessoas<input type="number" name="pessoas" min="1" max="6" value="2" required></label>
<p class="full"><button class="btn solid" type="submit">Montar pedido</button></p><output class="full" role="status"></output></form></section>''')

blocks="".join(f'<div id="{i}"><h2>{n}</h2><p>{d}</p><p>{" · ".join(l)}</p><p class="actions"><a class="btn" href="index.html#reserva">Consultar: {n}</a></p></div>' for i,n,d,l in rooms)
page("quartos.html","Quartos do Hotel da Serra","Apartamentos com e sem ar-condicionado e suíte no Hotel da Serra, em Teixeira.",f'<section class="pad"><h1>Os quartos</h1><p class="lead">Valores e disponibilidade pelo telefone {TEL}.</p><div class="four">{blocks}</div></section>',"quartos.html")
page("404.html","Página não encontrada no Hotel da Serra","O endereço não existe.",'<section class="pad center"><h1>Essa página não existe.</h1><a class="btn solid" href="index.html">Voltar ao início</a></section>')
open("favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="6" fill="#1e2a6e"/><text x="16" y="22" font-family="Georgia,serif" font-size="16" fill="#d9b344" text-anchor="middle">HS</text></svg>')
open("robots.txt","w").write("User-agent: *\nAllow: /\n")
