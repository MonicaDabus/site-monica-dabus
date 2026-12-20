#!/usr/bin/env python3
"""Gera as páginas do site da Mônica Dabus a partir dos dados deste diretório.

Uso:  python3 _gerador/gerar.py   (na raiz do repositório)

As páginas ficam escritas em HTML puro (bom para o Google e para a prévia do WhatsApp).
O que muda com frequência (mensagem da semana, palestras, imprensa, agenda, cartas,
reflexões) continua vindo de dados/*.json, editado pelo painel, e é lido pelo js/site.js.
A pasta _gerador não é publicada (o GitHub Pages ignora pastas que começam com "_").
"""
import json, html, os, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
AQUI = pathlib.Path(__file__).resolve().parent
# Endereço público do site (usado só na prévia do WhatsApp/Google). Trocar quando o domínio próprio estiver no ar.
BASE = "https://monicadabus.com.br/"
ANO = "2026"
# Marca: lírio em botão (escolhido pela Mônica em 19/12/2026)
LIRIO = '<svg class="lirio" viewBox="16 2 68 96" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"><path d="M50 6 C 59 20, 61 40, 50 60 C 39 40, 41 20, 50 6 Z"></path><path d="M48 60 C 33 56, 22 42, 20 20 C 30 30, 40 42, 48 60 Z"></path><path d="M52 60 C 67 56, 78 42, 80 20 C 70 30, 60 42, 52 60 Z"></path><path d="M50 84 C 42 82, 36 76, 33 68 C 42 70, 47 76, 50 84 Z"></path><path d="M50 84 C 58 82, 64 76, 67 68 C 58 70, 53 76, 50 84 Z"></path></g><path d="M50 60 V94" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"></path></svg>'

e = lambda s: html.escape(str(s or ""), quote=True)

base = json.load(open(AQUI / "livros-base.json", encoding="utf-8"))
est = json.load(open(AQUI / "estudos-base.json", encoding="utf-8"))
imprensa = json.load(open(RAIZ / "dados/imprensa.json", encoding="utf-8"))
palestras = json.load(open(RAIZ / "dados/palestras.json", encoding="utf-8"))
import hashlib
VER_CSS = hashlib.md5((RAIZ / "css/site.css").read_bytes()).hexdigest()[:8]
VER_JS = hashlib.md5((RAIZ / "js/site.js").read_bytes()).hexdigest()[:8]
viag = json.load(open(AQUI / "viagens.json", encoding="utf-8"))
viag["janelas"] = [viag["lancamentos"][1]]
msg = json.load(open(RAIZ / "dados/mensagem-da-semana.json", encoding="utf-8"))

SLUG = {"Grécia": "grecia", "França": "franca", "Os Druidas": "os-druidas", "Laços de Amor": "lacos-de-amor",
        "Os Mistérios Sagrados do Amor": "os-misterios-sagrados-do-amor", "Janelas do Infinito": "janelas-do-infinito",
        "O Sol da Verdade": "o-sol-da-verdade", "O Príncipe e o Profeta": "o-principe-e-o-profeta",
        "Fragmentos da Minha Mediunidade": "fragmentos-da-minha-mediunidade"}
ESGOTADO = {"Grécia", "Os Druidas"}
livros = []
for b in base["books"] + base["proprio"]:
    b = dict(b)
    b["slug"] = SLUG[b["t"]]
    b["proprio"] = bool(b.get("autor"))
    b["breve"] = b["y"] in ("Em breve", "Em revisão")
    livros.append(b)
romances = [b for b in livros if not b["proprio"]]
publicados = [b for b in romances if not b["breve"]]
por_titulo = {b["t"]: b for b in livros}

LIRIO_P = LIRIO.replace('class="lirio"', 'class="lirio-p"')
ORN = '<p class="orn" aria-hidden="true"><svg viewBox="0 0 160 30"><path d="M0 18h60M100 18h60" fill="none" stroke="currentColor" stroke-width="1"></path><circle cx="54" cy="18" r="1.6" fill="currentColor"></circle><circle cx="106" cy="18" r="1.6" fill="currentColor"></circle><g transform="translate(66.5 -1) scale(.34)"><g fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"><path d="M50 6 C 59 20, 61 40, 50 60 C 39 40, 41 20, 50 6 Z"></path><path d="M48 60 C 33 56, 22 42, 20 20 C 30 30, 40 42, 48 60 Z"></path><path d="M52 60 C 67 56, 78 42, 80 20 C 70 30, 60 42, 52 60 Z"></path><path d="M50 84 C 42 82, 36 76, 33 68 C 42 70, 47 76, 50 84 Z"></path><path d="M50 84 C 58 82, 64 76, 67 68 C 58 70, 53 76, 50 84 Z"></path></g><path d="M50 60 V94" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"></path></g></svg></p>'

ICONS = {
 "inicio": '<path d="M4 11 12 4l8 7v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/>',
 "livros": '<path d="M5 4h9a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h9"/>',
 "sobre": '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 "estudar": '<path d="M12 6c-2-1.5-5-2-8-1.5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5v-13c-3-.5-6 0-8 1.5z"/><path d="M12 6v13"/>',
 "contato": '<path d="M4 6h16v12H4z"/><path d="m4 7 8 6 8-6"/>',
 "reflexoes": '<path d="M19 4c-7 1-12 6-13 14"/><path d="M6 18 4 21"/><path d="M8 14c5 0 9-3 11-10"/>',
}
MENU = [("inicio", "Início", "index.html"), ("livros", "Livros", "livros/index.html"),
        ("sobre", "A Mônica e a Liz", "sobre/index.html"), ("reflexoes", "Reflexões", "reflexoes/index.html"),
        ("estudar", "Sugestões de estudo", "estudar/index.html"),
        ("contato", "Entre em contato", "contato/index.html")]
TAB_CURTO = {"sobre": "A Mônica"}


def page(path, title, desc, body, active, root, og_img="img/og-monica-dabus.jpg", jsonld=None, og_type="website"):
    url = BASE + path.replace("index.html", "")
    menu = "".join(f'<a href="{root}{h}"{" aria-current=page" if k == active else ""}>{e(n)}</a>' for k, n, h in MENU[1:])
    tab = "".join(f'<a href="{root}{h}"{" aria-current=page" if k == active else ""}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">{ICONS[k]}</svg>{e(TAB_CURTO.get(k, n))}</a>' for k, n, h in MENU)
    foot = "".join(f'<a href="{root}{h}">{e(n)}</a>' for k, n, h in MENU[1:])
    ld = f'\n<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    out = f'''<!DOCTYPE html>
<html lang="pt-BR" data-root="{root}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#FCF9F6">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Mônica Dabus">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(BASE + og_img)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}img/icone.svg?v=lirio" type="image/svg+xml">
<link rel="icon" href="{root}img/icone-32.png?v=lirio" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{root}img/icone-180.png?v=lirio">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}css/site.css?v={VER_CSS}">{ld}
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="top"><div class="wrap">
 <a class="logo" href="{root}index.html">{LIRIO}<b>Mônica Dabus</b></a>
 <nav class="menu" aria-label="Principal">{menu}</nav>
</div></header>
<main id="conteudo">
{body}
</main>
<footer class="foot"><div class="wrap">
 <div><a class="logo" href="{root}index.html">{LIRIO}<b>Mônica Dabus</b><span>romances do Espírito Liz</span></a>
 <p style="margin:14px 0 0;max-width:46ch">Toda a renda dos livros é destinada a entidades assistenciais.</p></div>
 <nav aria-label="Rodapé">{foot}</nav>
 <small>© {ANO} Mônica Dabus · Editora CEAC · Bauru, SP · Livros à venda na <a href="https://www.candeia.com/" target="_blank" rel="noopener">Candeia</a></small>
</div></footer>
<nav class="tabbar" aria-label="Navegação rápida">{tab}</nav>
<script src="{root}js/site.js?v={VER_JS}" defer></script>
</body>
</html>
'''
    dest = RAIZ / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out, encoding="utf-8")


def cover(b, root, eager=False, flag=True):
    tag = ""
    if flag and b["t"] in ESGOTADO:
        tag = '<span class="flag">esgotado</span>'
    if b.get("img"):
        return f'<span class="cover">{tag}<img src="{root}img/capa-{b["img"]}.jpg" alt="Capa do livro {e(b["t"])}" width="600" height="900"{"" if eager else " loading=lazy"}></span>'
    return f'<span class="cover text"><b>{e(b["t"])}</b><i>{e(b["s"])}</i></span>'


def shelf(lst, root):
    items = []
    for b in lst:
        items.append(f'<li><a href="{root}livros/{b["slug"]}/index.html">{cover(b, root)}<span class="yr">{e(b["y"])}</span><h3>{e(b["t"])}</h3><span class="sub">{e(b["s"])}</span></a></li>')
    return '<ul class="shelf">' + "".join(items) + "</ul>"


ano = lambda d: (d or "")[:4]
MES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]


def press_list(root):
    L = sorted([x for x in imprensa if x.get("titulo")], key=lambda x: x.get("data", ""), reverse=True)
    return "".join(f'<li><span class="meta">{e(x["veiculo"])} · {ano(x.get("data"))}</span><div><a class="t" href="{e(x["link"])}" target="_blank" rel="noopener">{e(x["titulo"])}</a></div></li>' for x in L)


def video_list(lst):
    return "".join(f'<li><span class="meta">{e(p.get("tipo"))} · {ano(p.get("data"))}</span><div><a class="t" href="{e(p["link"])}" target="_blank" rel="noopener">{e(p["titulo"])}</a>{"<p>" + e(p["descricao"]) + "</p>" if p.get("descricao") else ""}</div></li>' for p in lst)


DIALOG = '''<dialog id="rd" aria-labelledby="rdt"><button class="close" id="rdx" type="button" aria-label="Fechar">×</button>
<div class="txt"><div id="rdm"></div><span class="label" id="rdk"></span><h2 id="rdt"></h2><div class="body" id="rdb"></div></div></dialog>'''

import unicodedata as _ud
def slug_tema(k):
    import re
    k = _ud.normalize("NFD", k).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", k).strip("-")

def fotos(lst, root, cls="fotos"):
    li = "".join(f'<li><button type="button" class="fz" aria-label="Ampliar a foto: {e(leg)}"><img src="{root}{f}" alt="{e(leg)}" width="{w}" height="{h}" loading="lazy" decoding="async"></button><span>{e(leg)}</span></li>' for f, leg, w, h in lst)
    return f'<ul class="{cls}">{li}</ul>'

# viagens: (chave, país, livro, slug do livro ou None, fotos de capa do cartão)
VIAGENS = [("china", "China", "Ecos do Rio Li", None, [0, 4, 5], "Em revisão"),
           ("egito", "Egito", "O Príncipe e o Profeta", "o-principe-e-o-profeta", [5, 0, 2], "Em revisão"),
           ("praga", "Praga", "O Sol da Verdade", "o-sol-da-verdade", [0, 1, 7], "Publicado em 2025"),
           ("janelas", "Rio de Janeiro", "Janelas do Infinito", "janelas-do-infinito", [0], "Publicado em 2019"),
           ("budapeste", "Budapeste", "Laços de Amor", "lacos-de-amor", [0, 1], "Publicado em 2017"),
           ("irlanda", "Irlanda", "Os Druidas", "os-druidas", [0, 1, 2], "Publicado em 2015"),
           ("franca", "Carcassonne, França", "França", "franca", [0, 5, 9], "Publicado em 2014")]

def viagens_cards(root):
    out = []
    for k, pais, livro, slug, idx, sub in VIAGENS:
        imgs = "".join(f'<img src="{root}{viag[k][i][0]}" alt="" width="{viag[k][i][2]}" height="{viag[k][i][3]}" loading="lazy" decoding="async">' for i in idx)
        out.append(f'<li><a href="{root}caminhos/index.html#{k}"><span class="mos">{imgs}</span><span class="label">{e(pais)}</span><b>{e(livro)}</b><span class="muted small">{sub} · {len(viag[k])} {"foto" if len(viag[k])==1 else "fotos"}</span></a></li>')
    return '<ul class="trips">' + "".join(out) + "</ul>"

# viagens ligadas a cada livro (fotos em viagens.json)
VIAGEM_LIVRO = {"o-principe-e-o-profeta": "egito", "o-sol-da-verdade": "praga", "os-druidas": "irlanda", "franca": "franca", "lacos-de-amor": "budapeste"}
LANCAMENTO_LIVRO = {"o-sol-da-verdade": [0], "janelas-do-infinito": [1, 2]}

PESSOA = {"@context": "https://schema.org", "@type": "Person", "name": "Mônica Dabus",
          "description": "Médium psicógrafa e trabalhadora do CEAC, Centro Espírita Amor e Caridade, em Bauru (SP). Psicografou os romances do Espírito Liz.",
          "url": BASE, "image": BASE + "img/monica-sobre.jpg", "address": {"@type": "PostalAddress", "addressLocality": "Bauru", "addressRegion": "SP", "addressCountry": "BR"}}

# ---------------------------------------------------------------- INÍCIO
R = ""
destaque = por_titulo["O Sol da Verdade"]
msg_t = "“" + msg["texto"].strip().strip('"“”') + "”"
body = f'''
<section class="hero"><div class="wrap split">
 <div class="fade">
  <span class="label">Romances espíritas históricos pelo Espírito Liz</span>
  <h1>Histórias que atravessam <em>o tempo</em> para falar à alma</h1>
  <p class="lede">Da Grécia dos deuses ao Brasil Imperial, cada romance psicografado por Mônica Dabus convida a olhar a vida pela lente da imortalidade, do amor e da reencarnação.</p>
  <div class="actions"><a class="btn" href="livros/index.html">Conhecer os livros</a><a class="btn ghost" href="sobre/index.html">Quem é a Mônica</a></div>
 </div>
 <figure class="fade d2"><img class="livros" src="img/monica-manuscrito.jpg" alt="Mônica Dabus folheando um manuscrito, com o livro O Sol da Verdade sobre a mesa" width="853" height="1280" fetchpriority="high"><figcaption>Mônica Dabus revisando um manuscrito.</figcaption></figure>
</div></section>

<section class="sec" aria-labelledby="ultimo"><div class="wrap feature">
 <a href="livros/{destaque["slug"]}/index.html" aria-hidden="true" tabindex="-1">{cover(destaque, R)}</a>
 <div>
  <span class="label">Romance mais recente · {destaque["y"]}</span>
  <h2 id="ultimo">{e(destaque["t"])}</h2>
  <p class="muted" style="font-style:italic;font-size:20px;margin-top:-6px">{e(destaque["s"])}</p>
  <p>{e(destaque["d"][:330].rsplit(" ",1)[0])}…</p>
  <div class="actions"><a class="btn" href="livros/{destaque["slug"]}/index.html">Ler sobre o livro</a><a class="btn ghost" href="{e(destaque["buy"][0])}" target="_blank" rel="noopener">Comprar na Candeia</a></div>
 </div>
</div></section>

<section class="sec tight blush-g" aria-labelledby="todos"><div class="wrap">
 <div class="head"><h2 id="todos">Os livros da Liz</h2><p class="lede">Romances psicografados por Mônica Dabus, publicados pela Editora CEAC.</p></div>
 {shelf(romances + [por_titulo["Fragmentos da Minha Mediunidade"]], R)}
</div></section>

<section class="sec tight paper" aria-labelledby="cam"><div class="wrap">
 <div class="head"><h2 id="cam">Pelos caminhos da Liz</h2><p class="lede">A Mônica viajou aos lugares onde acontecem quase todos os romances da Liz. Veja as viagens e os livros que nasceram delas.</p></div>
 {viagens_cards(R)}
</div></section>

{ORN}

<section class="sec wine-g" aria-labelledby="mon"><div class="wrap split">
 <figure class="portrait" style="max-width:440px"><img src="img/monica-sobre.jpg" alt="Mônica Dabus segurando o livro O Sol da Verdade" width="1100" height="733" loading="lazy"></figure>
 <div>
  <h2 id="mon">A médium e a autora espiritual</h2>
  <p>Mônica Dabus é médium psicógrafa e trabalhadora do CEAC, Centro Espírita Amor e Caridade, em Bauru (SP). Há mais de uma década recebe os romances do Espírito Liz, que conduzem o leitor por diferentes épocas para mostrar que a alma é imortal e que cada existência é uma oportunidade de aprender a amar.</p>
  <p class="give">Toda a renda dos livros é destinada a entidades assistenciais.</p>
  <div class="actions"><a class="more" href="sobre/index.html">Conhecer a Mônica e a Liz</a></div>
 </div>
</div></section>

<section class="sec temas-sec" aria-labelledby="portas"><div class="wrap">
 <div class="head center-h"><span class="label">Sugestões de estudo</span><h2 id="portas">Temas para estudar</h2><p class="lede">Escolha um assunto e veja as leituras que a Mônica indica.</p></div>
 <ul class="temas-ini">{"".join(f'<li><a href="estudar/index.html#tema-{slug_tema(t["k"])}" title="{e(t["f"])}">{e(t["k"])}</a></li>' for t in est["temas"])}</ul>
 <p class="more-l"><a href="estudar/index.html">Ver todas as sugestões de estudo</a></p>
</div></section>

<section class="sec" aria-labelledby="imp"><div class="wrap">
 <div class="head"><h2 id="imp">Na imprensa</h2><p class="lede">Entrevistas e matérias sobre a Mônica e os livros da Liz.</p></div>
 <ul class="list" id="imprensa">{press_list(R)}</ul>
</div></section>

<section class="sec blush-g center" aria-labelledby="msgh"><div class="wrap">
 {LIRIO_P}
 <h2 class="label" id="msgh" style="font-size:16px">Mensagem da semana</h2>
 <p class="quote" id="msg-t">{e(msg_t)}</p>
 <span class="cite" id="msg-f">{e(msg.get("fonte"))}</span>
</div></section>

<section class="sec tight" aria-labelledby="novos"><div class="wrap">
 <div class="split" style="align-items:start">
  <div><h2 id="novos">Novas obras a caminho</h2></div>
  <ul class="list">
   <li><span class="meta">Em revisão</span><div><a class="t" href="livros/o-principe-e-o-profeta/index.html">O Príncipe e o Profeta</a><p>A jornada espiritual de Ramsés e Moisés, dois destinos entrelaçados no Egito dos faraós.</p></div></li>
   <li><span class="meta">Em revisão</span><div><b>Ecos do Rio Li</b><p>Um novo romance da Liz ambientado na China milenar, entre a cultura antiga e as vidas passadas de seus personagens.</p></div></li>
  </ul>
 </div>
</div></section>

<section class="sec wine" aria-labelledby="fale"><div class="wrap split">
 <div><h2 id="fale">Fale com a Mônica</h2><p class="lede">Convites para palestras em centros espíritas, mensagens de leitores e pedidos de livros.</p></div>
 <div><a class="btn light" href="contato/index.html">Escrever para a Mônica</a></div>
</div></section>
'''
page("index.html", "Mônica Dabus, médium psicógrafa: romances espíritas do Espírito Liz",
     "Mônica Dabus, médium psicógrafa do CEAC de Bauru (SP). Romances espíritas históricos do Espírito Liz, publicados pela Editora CEAC.",
     body, "inicio", "", jsonld=PESSOA)

# ---------------------------------------------------------------- LIVROS
R = "../"
ordem = sorted(publicados, key=lambda b: b["y"])
tl = []
for w, t, l, i in est["tlData"]:
    if i >= 0:
        b = por_titulo[t]
        tl.append(f'<li><span class="when">{e(w)}</span><a href="{b["slug"]}/index.html">{e(t)}</a><span class="where">{e(l)}</span></li>')
    else:
        tl.append(f'<li><span class="when">{e(w)}</span><b>{e(t)}</b><span class="where">{e(l)}</span></li>')
body = f'''
<section class="sec"><div class="wrap">
 <div class="head"><h1>Os livros da Liz</h1><p class="lede">Romances espíritas históricos psicografados por Mônica Dabus e publicados pela Editora CEAC. Toque em um livro para ler a sinopse e saber onde comprar.</p></div>
 {shelf(romances, R)}
 <p class="muted small" style="margin-top:30px">Grécia e Os Druidas estão esgotados na editora e podem ser encontrados em sebos.</p>
</div></section>

<section class="sec tight paper" aria-labelledby="comecar"><div class="wrap split" style="align-items:start">
 <div>
  <h2 id="comecar">Por qual livro começar?</h2>
  <p>A Mônica recomenda que o leitor novo comece por <a href="grecia/index.html"><i>Grécia</i></a> e siga a ordem histórica das histórias, mostrada ao lado.</p>
  <p class="muted">Grécia e Os Druidas estão esgotados na editora. Os botões desses livros abrem uma busca em sebos.</p>
 </div>
 <div>
  <h2 class="h3" style="font-size:clamp(28px,3vw,36px)">Uma família de Espíritos através dos séculos</h2>
  <p class="muted">Os romances acompanham Espíritos que se reencontram em diferentes épocas para aprender, reparar e amar. Na ordem em que as histórias acontecem:</p>
  <ol class="time">{"".join(tl)}</ol>
 </div>
</div></section>

<section class="sec tight" aria-labelledby="cam"><div class="wrap">
 <div class="head"><h2 id="cam">Pelos caminhos da Liz</h2><p class="lede">A Mônica viajou aos lugares onde acontecem quase todos os romances. Veja as viagens e os livros que nasceram delas.</p></div>
 {viagens_cards(R)}
</div></section>

<section class="sec tight paper" aria-labelledby="pub"><div class="wrap split">
 <figure class="foto-livros"><img src="../img/monica-livros.jpg" alt="Mônica Dabus sorrindo e estendendo uma pilha com os seus livros" width="854" height="1280" loading="lazy"></figure>
 <div><h2 id="pub">Publicados pela Editora CEAC</h2>
 <p>Os livros da Liz são editados pela Editora CEAC, a editora do Centro Espírita Amor e Caridade.</p>
 <p class="give">Toda a renda dos livros é destinada a entidades assistenciais.</p></div>
</div></section>

<section class="sec tight" aria-labelledby="propria"><div class="wrap feature">
 <a href="fragmentos-da-minha-mediunidade/index.html" aria-hidden="true" tabindex="-1">{cover(por_titulo["Fragmentos da Minha Mediunidade"], R)}</a>
 <div><span class="label">Da própria Mônica · 2022</span><h2 id="propria">Fragmentos da Minha Mediunidade</h2>
 <p>Um relato sincero de como a mediunidade se desenvolveu em sua vida, das primeiras visões na infância à psicografia dos romances da Liz.</p>
 <div class="actions"><a class="btn" href="fragmentos-da-minha-mediunidade/index.html">Ler sobre o livro</a></div></div>
</div></section>
'''
page("livros/index.html", "Os livros da Liz · Mônica Dabus",
     "Os romances espíritas históricos do Espírito Liz, psicografados por Mônica Dabus: Grécia, França, Os Druidas, Laços de Amor, Os Mistérios Sagrados do Amor, Janelas do Infinito e O Sol da Verdade.",
     body, "livros", R)

# ---------------------------------------------------------------- PÁGINA DE CADA LIVRO
R = "../../"
seq = [b for b in livros]
for idx, b in enumerate(seq):
    prev_b = seq[idx - 1] if idx > 0 else None
    next_b = seq[idx + 1] if idx + 1 < len(seq) else None
    autoria = [("Autora", "Mônica Dabus")] if b["proprio"] else [("Autora espiritual", "Liz"), ("Psicografia", "Mônica Dabus")]
    facts = autoria + [("Editora", "Editora CEAC")]
    if not b["breve"]:
        facts.append(("Publicado em", b["y"]))
    facts.append(("Época e lugar" if not b["proprio"] else "Gênero", b["lugar"]))
    dl = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in facts)
    buy = ""
    if b.get("buy"):
        buy = f'<div class="buy"><a class="btn" href="{e(b["buy"][0])}" target="_blank" rel="noopener">{e(b["buy"][1])}</a></div>'
        if b["t"] in ESGOTADO:
            buy += '<p class="note">Este livro está esgotado na editora. O botão abre uma busca em sebos na Estante Virtual.</p>'
    elif b["breve"]:
        buy = '<p class="note">Este livro está em revisão. Assim que estiver à venda pela Editora CEAC, o link de compra aparece aqui.</p>'
    pager = '<nav class="pager" aria-label="Outros livros">'
    if prev_b:
        pager += f'<a href="../{prev_b["slug"]}/index.html"><small>Livro anterior</small><b>{e(prev_b["t"])}</b></a>'
    if next_b:
        pager += f'<a class="nx" href="../{next_b["slug"]}/index.html"><small>Próximo livro</small><b>{e(next_b["t"])}</b></a>'
    pager += "</nav>"
    ld = {"@context": "https://schema.org", "@type": "Book", "name": b["t"] + ": " + b["s"], "inLanguage": "pt-BR",
          "publisher": {"@type": "Organization", "name": "Editora CEAC"}, "description": b["d"],
          "url": BASE + f"livros/{b['slug']}/"}
    if b["proprio"]:
        ld["author"] = {"@type": "Person", "name": "Mônica Dabus"}
    else:
        ld["author"] = {"@type": "Person", "name": "Liz (Espírito)"}
        ld["contributor"] = {"@type": "Person", "name": "Mônica Dabus", "description": "médium psicógrafa"}
    if not b["breve"]:
        ld["datePublished"] = b["y"]
    if b.get("img"):
        ld["image"] = BASE + f"img/capa-{b['img']}.jpg"
    extra = ""
    if b["slug"] in VIAGEM_LIVRO:
        extra += f'''<section class="sec tight" aria-labelledby="cam"><div class="wrap">
 <div class="head"><h2 id="cam">Pelos caminhos da Liz</h2><p class="lede">Lugares que a Mônica visitou, cenários deste livro.</p></div>
 {fotos(viag[VIAGEM_LIVRO[b["slug"]]], R)}
 <p style="margin-top:26px"><a class="more" href="{R}caminhos/index.html">Ver todas as viagens</a></p>
</div></section>'''
    if b["slug"] in LANCAMENTO_LIVRO:
        extra += f'''<section class="sec tight" aria-labelledby="lan"><div class="wrap">
 <div class="head"><h2 id="lan">No lançamento</h2><p class="lede">Encontros com os leitores na noite de autógrafos.</p></div>
 {fotos([viag["lancamentos"][i] for i in LANCAMENTO_LIVRO[b["slug"]]], R, "fotos solo")}
</div></section>'''
    nome_busca = b["t"].split(" Minha")[0] if b["proprio"] else b["t"]
    body = f'''
<section class="sec"><div class="wrap">
 <p class="crumb"><a href="../index.html">Livros</a> › {e(b["t"])}</p>
 <article class="book">
  <div>{cover(b, R, eager=True)}</div>
  <div>
   <h1>{e(b["t"])}</h1>
   <p class="subt">{e(b["s"])}</p>
   <dl class="facts">{dl}</dl>
   <h2 class="label" style="font-size:16px">Sinopse</h2>
   <p>{e(b["d"])}</p>
   {buy}
   <p class="muted small" style="margin-top:22px">Toda a renda dos livros é destinada a entidades assistenciais.</p>
  </div>
 </article>
</div></section>
<section class="sec tight paper" id="book-media" data-book="{e(nome_busca)}" hidden aria-labelledby="bm"><div class="wrap">
 <div class="head"><h2 id="bm">Lançamento e entrevistas</h2><p class="lede">Vídeos e matérias sobre este livro.</p></div>
 <ul class="list" id="book-media-list"></ul>
</div></section>
{extra}
{ORN}
<section class="sec tight"><div class="wrap">{pager}</div></section>
{DIALOG}
'''
    og = f"img/capa-{b['img']}.jpg" if b.get("img") else "img/og-monica-dabus.jpg"
    titulo = f"{b['t']}: {b['s']}" if not b["proprio"] else b["t"]
    page(f"livros/{b['slug']}/index.html", f"{titulo} · Mônica Dabus",
         (b["d"][:155].rsplit(" ", 1)[0] + "…"), body, "livros", R, og_img=og, jsonld=ld, og_type="book")

# ---------------------------------------------------------------- PELOS CAMINHOS DA LIZ
R = "../"
body = f'''
<section class="sec"><div class="wrap">
 <div class="head"><h1>Pelos caminhos da Liz</h1><p class="lede">A Mônica viajou aos lugares onde acontecem quase todos os romances da Liz. Cada viagem está ligada ao livro que ela inspirou, começando pelas mais recentes.</p></div>
 {viagens_cards(R)}
</div></section>
<section class="sec tight paper" id="china" aria-labelledby="ch"><div class="wrap trip">
 <div class="tripbook"><span class="cover text"><b>Ecos do Rio Li</b><i>Em revisão</i></span></div>
 <div>
  <span class="label">Ecos do Rio Li · em revisão</span><h2 id="ch">China</h2><p class="lede">O Rio Li, os jardins clássicos e a antiga Xi'an, cenários do novo romance da Liz.</p>
  {fotos(viag["china"], R)}
 </div>
</div></section>
<section class="sec tight" id="egito" aria-labelledby="eg"><div class="wrap trip">
 <a class="tripbook" href="../livros/o-principe-e-o-profeta/index.html">{cover(por_titulo["O Príncipe e o Profeta"], R)}<span class="more">Conhecer o livro</span></a>
 <div>
  <span class="label">O Príncipe e o Profeta · em revisão</span><h2 id="eg">Egito</h2><p class="lede">Os templos de Ramsés II, o Vale dos Reis e o Nilo, cenários da jornada de Ramsés e Moisés.</p>
  {fotos(viag["egito"], R)}
 </div>
</div></section>
<section class="sec tight paper" id="praga" aria-labelledby="pr"><div class="wrap trip">
 <a class="tripbook" href="../livros/o-sol-da-verdade/index.html">{cover(por_titulo["O Sol da Verdade"], R)}<span class="more">Conhecer o livro</span></a>
 <div>
  <span class="label">O Sol da Verdade</span><h2 id="pr">Praga</h2><p class="lede">A Capela de Belém, onde Jan Hus pregava, e as ruas da velha Praga, cenários de O Sol da Verdade.</p>
  {fotos(viag["praga"], R)}
 </div>
</div></section>
<section class="sec tight" id="janelas" aria-labelledby="ja"><div class="wrap trip">
 <a class="tripbook" href="../livros/janelas-do-infinito/index.html">{cover(por_titulo["Janelas do Infinito"], R)}<span class="more">Conhecer o livro</span></a>
 <div>
  <span class="label">Janelas do Infinito · um romance no Brasil Imperial</span><h2 id="ja">Rio de Janeiro</h2><p class="lede">Janelas do Infinito se passa no Rio de Janeiro do tempo do Império. Aqui, a noite de lançamento do livro, com a família.</p>
  {fotos(viag["janelas"], R, "fotos solo")}
 </div>
</div></section>
<section class="sec tight paper" id="budapeste" aria-labelledby="bu"><div class="wrap trip">
 <a class="tripbook" href="../livros/lacos-de-amor/index.html">{cover(por_titulo["Laços de Amor"], R)}<span class="more">Conhecer o livro</span></a>
 <div>
  <span class="label">Laços de Amor · um romance no Principado de Kiev</span><h2 id="bu">Budapeste</h2><p class="lede">Budapeste, às margens do Danúbio, é um dos lugares por onde passa a história de Laços de Amor.</p>
  {fotos(viag["budapeste"], R)}
 </div>
</div></section>
<section class="sec tight" id="irlanda" aria-labelledby="ir"><div class="wrap trip">
 <a class="tripbook" href="../livros/os-druidas/index.html">{cover(por_titulo["Os Druidas"], R)}<span class="more">Conhecer o livro</span></a>
 <div>
  <span class="label">Os Druidas</span><h2 id="ir">Irlanda</h2><p class="lede">Os túmulos milenares de Brú na Bóinne, a Colina de Tara e o vale de Glendalough, cenários de Os Druidas.</p>
  {fotos(viag["irlanda"], R)}
 </div>
</div></section>
<section class="sec tight paper" id="franca" aria-labelledby="fr"><div class="wrap trip">
 <a class="tripbook" href="../livros/franca/index.html">{cover(por_titulo["França"], R)}<span class="more">Conhecer o livro</span></a>
 <div>
  <span class="label">França · um romance no tempo dos cátaros</span><h2 id="fr">Carcassonne</h2><p class="lede">A cidade medieval de Carcassonne e as paisagens do sul da França, terra dos cátaros.</p>
  {fotos(viag["franca"], R)}
 </div>
</div></section>
'''
page("caminhos/index.html", "Pelos caminhos da Liz: fotos das viagens · Mônica Dabus",
     "Fotos das viagens de Mônica Dabus aos lugares onde acontecem os romances do Espírito Liz: China, Egito, Praga, Rio de Janeiro, Budapeste, Irlanda e França.",
     body, "livros", R, og_img=viag["egito"][5][0])

# ---------------------------------------------------------------- A MÔNICA E A LIZ
R = "../"
body = f'''
<section class="sec"><div class="wrap split sobre">
 <figure class="portrait"><img src="../img/monica-sobre.jpg" alt="Mônica Dabus segurando o livro O Sol da Verdade" width="1100" height="733" fetchpriority="high"></figure>
 <div>
  <h1>Mônica Dabus</h1>
  <p class="lede">Mônica Dabus é médium psicógrafa e dedica sua vida ao estudo e à vivência da Doutrina Espírita.</p>
  <p>Formada em Desenho Industrial pela Unesp, chegou ao CEAC, Centro Espírita Amor e Caridade, em Bauru (SP), no ano 2000, e logo passou a integrar a diretoria da casa. Hoje é diretora de doutrina e atua também como passista e atendente fraterna, acolhendo quem chega à casa em busca de consolo e esclarecimento.</p>
  <p>Em 2003, após concluir um curso de Espiritismo e Mediunidade, passou a desenvolver atividades mediúnicas, especialmente a psicografia. Foram dez anos de exercícios com a Liz, sob a orientação de Richard Simonetti e do professor Carlos Eduardo Noronha Luz, até a publicação do primeiro romance, em 2013. Desde então, ela recebe pela psicografia os romances históricos do Espírito Liz. São histórias que atravessam o tempo, da Grécia antiga ao Egito dos faraós, da França dos cátaros à Boêmia de Jan Hus, e que convidam o leitor a olhar a vida pela lente da imortalidade da alma, da reencarnação e do amor que nunca se perde.</p>
  <p>Para cada obra, Mônica faz questão de ir até os lugares onde as histórias aconteceram. Caminha pelos templos, ruas e paisagens que aparecem nas páginas, estuda a cultura de cada época e volta com o coração cheio de imagens que ajudam a dar vida aos livros. Suas viagens mais recentes foram ao Egito e à China, cenários das próximas obras da Liz. <a href="../caminhos/index.html">Veja as fotos das viagens.</a></p>
  <p>Também é autora de <a href="../livros/fragmentos-da-minha-mediunidade/index.html"><i>Fragmentos da minha mediunidade</i></a>, em que conta, com simplicidade e sinceridade, como a mediunidade foi se desenvolvendo em sua vida, sob a orientação da Liz.</p>
  <p>Mãe de Daniele, Mariana e Gabriel e avó de Laura e Lívia, Mônica criou este espaço para que os livros da Liz cheguem a mais pessoas e para que cada leitor encontre, nessas histórias, um convite a estudar, refletir e amar mais.</p>
  <div class="stats"><div><b>2013</b>primeiro romance</div><div><b>7</b>romances da Liz</div><div><b>8</b>livros publicados</div></div>
  <p class="give">Toda a renda dos livros é destinada a entidades assistenciais.</p>
 </div>
</div></section>

<section class="sec wine" aria-labelledby="liz"><div class="wrap liz">
 <div class="mark" aria-hidden="true">Liz</div>
 <div>
  <h2 id="liz">A autora espiritual</h2>
  <p>Liz é o Espírito que assina os romances psicografados por Mônica Dabus. Quando se deixa perceber pela médium, apresenta-se com uma vestimenta hindu. Com delicadeza e profundidade, ela conduz o leitor por diferentes épocas e civilizações, revelando que a vida não começa no berço nem termina no túmulo, e que cada existência é uma nova oportunidade de aprender e de amar.</p>
  <p>Em seus livros, personagens se reencontram através dos séculos para reparar erros, fortalecer laços e seguir crescendo. A pesquisa histórica dá cenário às histórias; os princípios da Codificação de Allan Kardec dão a elas o seu sentido mais profundo.</p>
  <p>Desde 2013, são sete romances da Liz publicados pela Editora CEAC. Outros dois estão em revisão: <i>O Príncipe e o Profeta</i>, um romance no Egito Antigo, e <i>Ecos do Rio Li</i>, ambientado na China milenar.</p>
  <p style="margin-top:18px"><a href="../livros/index.html">Conhecer os livros da Liz</a></p>
 </div>
</div></section>

<section class="sec" id="mediunidade" aria-labelledby="medh"><div class="wrap split" style="align-items:start">
 <div>
  <h2 id="medh">A psicografia</h2>
  <p>Para o Espiritismo, a mediunidade é uma faculdade natural do ser humano, que permite perceber a influência dos Espíritos e servir de intermediário para suas comunicações.</p>
  <p>A psicografia é a forma de mediunidade em que o Espírito se comunica pela escrita, usando a mão do médium. Allan Kardec estudou esse fenômeno em <i>O Livro dos Médiuns</i>, mostrando que ele acontece segundo leis naturais, sem nada de sobrenatural ou milagroso.</p>
  <p>O médium não é autor das ideias, mas também não é uma máquina: seu preparo, seu estudo e sua conduta moral influenciam a qualidade da comunicação. Por isso, a psicografia séria pede disciplina, humildade e estudo constante.</p>
  <blockquote class="kardec">“Toda pessoa que sente num grau qualquer a influência dos Espíritos é — por isso mesmo — um médium. Esta faculdade é inerente ao homem e, por conseguinte, não é um privilégio exclusivo.”<cite>Texto da obra: Allan Kardec, <i>O Livro dos Médiuns</i>, item 159</cite></blockquote>
 </div>
 <div>
  <h3 style="margin-bottom:22px">Como o trabalho acontece</h3>
  <ol class="steps">
   <li><div><h3>Preparação</h3><p>Prece, harmonização e um ambiente sereno abrem cada momento de escrita.</p></div></li>
   <li><div><h3>A escrita</h3><p>Liz transmite a narrativa e Mônica escreve, em sessões regulares, ao longo de meses.</p></div></li>
   <li><div><h3>Pesquisa e viagem</h3><p>Mônica visita os lugares das histórias e estuda a cultura de cada época.</p></div></li>
   <li><div><h3>Revisão e estudo</h3><p>O texto é revisado com cuidado e confrontado com os princípios da Codificação.</p></div></li>
   <li><div><h3>Publicação</h3><p>A obra é editada pela Editora CEAC. Toda a renda dos livros é destinada a entidades assistenciais.</p></div></li>
  </ol>
  <p><a class="more" href="../estudar/index.html#perguntas">Dúvidas sobre mediunidade</a></p>
 </div>
</div></section>

<section class="sec paper" id="agenda-imprensa" aria-labelledby="agh"><div class="wrap">
 <div class="head"><h2 id="agh">Agenda e imprensa</h2></div>
 <div class="split" style="align-items:start">
  <div>
   <h3>Próximos encontros</h3>
   <ul class="list" id="agenda" hidden></ul>
   <div class="invite" id="agenda-convite"><p>Palestras, lançamentos e encontros da Mônica aparecem aqui assim que forem marcados. Quer levar a Mônica ao seu centro espírita?</p><a class="btn ghost" href="../contato/index.html?assunto=Convite%20para%20palestra">Convidar a Mônica</a></div>
  </div>
  <div>
   <h3>Na imprensa</h3>
   <ul class="list" id="imprensa">{press_list(R)}</ul>
  </div>
 </div>
</div></section>

<section class="sec" aria-labelledby="cartash"><div class="wrap narrow">
 <h2 id="cartash">Cartas de leitores</h2>
 <ul class="list" id="cartas" hidden></ul>
 <div class="invite" style="margin-top:20px"><p>Algum livro da Liz tocou a sua vida? Escreva para a Mônica. Com a sua autorização, seu primeiro nome, sua cidade e a sua carta podem aparecer aqui.</p><a class="btn ghost" href="../contato/index.html?assunto=Carta%20de%20leitor">Enviar minha carta</a></div>
</div></section>
'''
page("sobre/index.html", "A Mônica e a Liz · Mônica Dabus",
     "Quem é Mônica Dabus, médium psicógrafa do CEAC de Bauru (SP), e quem é Liz, o Espírito que assina os romances. Como acontece a psicografia.",
     body, "sobre", R, jsonld=PESSOA)

# ---------------------------------------------------------------- ESTUDAR
tri = {t["k"]: t for t in est["trilhas"]}
import re as _re, unicodedata as _ud
def _slug(t):
    t = _ud.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")
CAPAS_FIXAS = {"Fragmentos da minha mediunidade": "capa-fragmentos.jpg",
               "As obras de André Luiz": "leituras/nosso-lar.jpg",
               "As obras de André Luiz, começando por Nosso Lar": "leituras/nosso-lar.jpg"}
def capa(titulo, autor, i):
    f = CAPAS_FIXAS.get(titulo)
    if f is None and (RAIZ / "img/leituras" / (_slug(titulo) + ".jpg")).exists():
        f = "leituras/" + _slug(titulo) + ".jpg"
    if f:
        import hashlib
        v = hashlib.md5((RAIZ / "img" / f).read_bytes()).hexdigest()[:8]
        return f'<span class="cover"><img src="../img/{f}?v={v}" alt="Capa de {e(titulo)}" loading="lazy" width="200" height="300"></span>'
    return f'<span class="cover text t{i % 3}" aria-hidden="true"><b>{e(titulo)}</b><i>{e(autor)}</i></span>'
def livro(it, i, n=None):
    t, a = it[0], it[1]
    c = f'<em>{e(it[2])}</em>' if len(it) > 2 and it[2] else ""
    num = f'<span class="n">{n}</span>' if n else ""
    cp = capa(t, a, i)
    if 'cover text' in cp:
        return f'<li>{num}{cp}<b class="sr">{e(t)}</b><span class="sr">{e(a)}</span>{c}</li>'
    return f'<li>{num}{cp}<b>{e(t)}</b><span>{e(a)}</span>{c}</li>'
def carrossel(itens, numerar=False, rotulo=""):
    lis = "".join(livro(it, i, i + 1 if numerar else None) for i, it in enumerate(itens))
    tag = "ol" if numerar else "ul"
    return f'<{tag} class="carrossel" tabindex="0" aria-label="{e(rotulo)}">{lis}</{tag}>'
def trail(t, idattr=""):
    return f'<article class="trail"{idattr}><h3>{e(t["k"])}</h3><p class="for">{e(t["f"])}</p>{carrossel(t["l"], True, "Livros da trilha " + t["k"])}</article>'
faqs = "".join(f'<details{"" if i else " open"}><summary>{e(q)}</summary><div class="ans"><p style="margin:0">{e(a)}</p><q>{e(c)}</q><small>Texto da obra: {e(r)}</small></div></details>' for i, (q, a, c, r) in enumerate(est["faqs"]))
def tema_q(t):
    return f'<p class="tip"><q>{e(t["q"])}</q> <small>— Mônica</small></p>' if t.get("q") else ""
temas = "".join(f'<article id="tema-{slug_tema(t["k"])}"><h3>{e(t["k"])}</h3><p>{e(t["f"])}</p>{tema_q(t)}{carrossel(t["l"], False, "Livros sobre " + t["k"])}</article>' for t in est["temas"])
refs = "".join(f'<li><span class="meta">{e(a)}</span><div><b>{e(t)}</b><p>{e(d.split(". ")[0])}.</p></div></li>' for t, a, d in est["refs"])
vids = sorted([p for p in palestras if p.get("titulo") and not p.get("exemplo")], key=lambda p: p.get("data", ""), reverse=True)
body = f'''
<section class="sec"><div class="wrap">
 <div class="head" style="margin-bottom:0"><h1>Sugestões de estudo</h1><p class="lede">Caminhos de leitura, perguntas frequentes e palestras, para quem deseja conhecer a Doutrina Espírita ou aprofundar o estudo.</p>
 <nav class="subnav" aria-label="Nesta página"><a href="#perda">Para quem perdeu alguém</a><a href="#trilhas">Trilhas de estudo</a><a href="#perguntas">Perguntas frequentes</a><a href="#palestras-h">Palestras e vídeos</a><a href="#reflexoes-h">Reflexões</a><a href="#temas">Leituras por tema</a></nav></div>
</div></section>

<section class="sec tight paper" id="perda" aria-labelledby="perdah"><div class="wrap split" style="align-items:start">
 <div>
  <h2 id="perdah">Para quem está passando por uma perda</h2>
  <p>A saudade de quem partiu é uma das dores mais fundas. O Espiritismo ensina que a vida continua, que os laços de amor não se rompem com a morte do corpo e que o reencontro é uma certeza.</p>
  <div class="care">
   <p><b>Ninguém precisa atravessar isso sem apoio.</b> O atendimento fraterno do CEAC e das casas espíritas é um espaço gratuito de escuta e acolhimento.</p>
   <p>Se a dor estiver pesada demais, ligue para o <b>CVV, no 188</b>. A ligação é gratuita e o atendimento funciona 24 horas, todos os dias.</p>
  </div>
 </div>
 {trail(tri["Quem passa por uma perda"])}
</div></section>

<section class="sec tight" id="trilhas" aria-labelledby="trilhash"><div class="wrap">
 <div class="head"><h2 id="trilhash">Trilhas de estudo</h2><p class="lede">Caminhos de leitura para seguir no seu ritmo.</p></div>
 <div class="trails">{trail(tri["Para quem está começando"])}{trail(tri["Médiuns em formação"])}</div>
</div></section>

{ORN}

<section class="sec tight" id="perguntas" aria-labelledby="faqh"><div class="wrap split" style="align-items:start">
 <div><h2 id="faqh">Dúvidas sobre mediunidade</h2><p class="muted">Respostas simples, com a indicação de onde o tema aparece nas obras de Allan Kardec, para quem quiser aprofundar. Citações da tradução de Ery Lopes.</p></div>
 <div>{faqs}</div>
</div></section>

<section class="sec paper" aria-labelledby="palestras-h"><div class="wrap">
 <div class="head"><h2 id="palestras-h">Palestras e vídeos</h2><p class="lede">Palestras da Mônica, noites de lançamento e entrevistas.</p></div>
 <ul class="list" id="palestras">{video_list(vids)}</ul>
</div></section>

<section class="sec tight" aria-labelledby="reflexoes-h"><div class="wrap narrow">
 <h2 id="reflexoes-h">Reflexões</h2>
 <ul class="list" id="reflexoes" hidden></ul>
 <div class="invite" id="reflexoes-convite" style="margin-top:16px"><p>Aqui a Mônica vai publicar reflexões sobre mediunidade, atendimento fraterno, o Evangelho e as viagens que inspiram os livros. A primeira está sendo preparada.</p><a class="more" href="../reflexoes/index.html">Conhecer a página de Reflexões</a></div>
</div></section>

<section class="sec tight paper" id="temas" aria-labelledby="temash"><div class="wrap">
 <div class="head"><h2 id="temash">Leituras por tema</h2><p class="lede">Os livros que a Mônica indica para cada tema, com os comentários dela. Uma primeira seleção, que vai crescer com o tempo.</p></div>
 <div class="themes">{temas}</div>
</div></section>

<section class="sec tight" aria-labelledby="refh"><div class="wrap">
 <div class="head"><h2 id="refh">As Obras Básicas</h2></div>
 <ul class="list">{refs}</ul>
</div></section>
{DIALOG}
'''
page("estudar/index.html", "Estudar o Espiritismo · Mônica Dabus",
     "Trilhas de leitura, consolo para quem perdeu alguém, perguntas frequentes sobre mediunidade com citações de Kardec e palestras de Mônica Dabus.",
     body, "estudar", R)

# Reflexões (blog): conteúdo vem de dados/reflexoes.json, editado no painel
R = "../"
body = f'''
<section class="sec"><div class="wrap">
 <div id="ref-capa" class="head"><h1>Reflexões</h1><p class="lede">Textos da Mônica sobre mediunidade, atendimento fraterno, o Evangelho e as viagens que inspiram os livros da Liz.</p></div>
 <ul class="refs" id="ref-lista" hidden></ul>
 <div class="invite" id="ref-convite"><h3>A primeira reflexão está sendo preparada</h3><p>Em breve, a Mônica vai publicar aqui textos para ler com calma, sobre os temas que ela estuda e vive no dia a dia do CEAC.</p><a class="more" href="{R}estudar/index.html#palestras-h">Enquanto isso, assista às palestras</a></div>
 <article class="ref-ler wrap narrow" id="ref-ler" hidden></article>
</div></section>
'''
page("reflexoes/index.html", "Reflexões · Mônica Dabus",
     "Reflexões de Mônica Dabus sobre mediunidade, atendimento fraterno, o Evangelho e as viagens que inspiram os romances do Espírito Liz.",
     body, "reflexoes", R)

# ---------------------------------------------------------------- CONTATO
body = '''
<section class="sec"><div class="wrap split" style="align-items:start">
 <div>
  <h1>Fale com a Mônica</h1>
  <p class="lede">Envie sua mensagem, convide a Mônica para uma palestra ou peça informações sobre os livros.</p>
  <ul class="list" style="margin-top:26px">
   <li><span class="meta">Palestras</span><div><p style="margin:0">Convites de centros espíritas e eventos.</p></div></li>
   <li><span class="meta">Livros</span><div><p style="margin:0">Pedidos, lançamentos e informações. Os livros estão à venda na <a href="https://www.candeia.com/" target="_blank" rel="noopener">Candeia</a>.</p></div></li>
   <li><span class="meta">Leitores</span><div><p style="margin:0">Cartas e mensagens sobre os livros da Liz.</p></div></li>
  </ul>
 </div>
 <form class="form" id="contato-form" novalidate>
  <div class="two">
   <div class="field"><label for="nome">Seu nome</label><input id="nome" name="nome" autocomplete="name" required></div>
   <div class="field"><label for="email">Seu e-mail</label><input id="email" name="email" type="email" autocomplete="email" required></div>
  </div>
  <div class="field"><label for="assunto">Assunto</label><select id="assunto" name="assunto"><option>Mensagem para a Mônica</option><option>Convite para palestra</option><option>Pedido de livros</option><option>Carta de leitor</option></select></div>
  <div class="field"><label for="mensagem">Sua mensagem</label><textarea id="mensagem" name="mensagem" required></textarea></div>
  <div><button class="btn" type="submit">Enviar mensagem</button></div>
  <p class="status" id="status" role="status" tabindex="-1">O envio pelo site ainda está sendo ligado ao e-mail da Mônica, e esta mensagem não foi enviada. Por favor, tente novamente em alguns dias.</p>
 </form>
</div></section>
'''
page("contato/index.html", "Contato · Mônica Dabus",
     "Fale com Mônica Dabus: convites para palestras em centros espíritas, mensagens de leitores e pedidos de livros.",
     body, "contato", R)

print("Páginas geradas.")
