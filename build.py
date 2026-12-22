#!/usr/bin/env python3
"""Gera o site estático do Alma a partir de modelos simples (sem dependências).
Saída em ./site — é essa pasta que vai para a hospedagem."""
import unicodedata
import os, re, shutil, html, json, hashlib

RAIZ = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(RAIZ, "site")
LOJA = "https://almamateriaisartisticos.com.br"
APP = "https://app.almaestudosvisuais.com.br"
LOGO = open(os.path.join(RAIZ, "img", "logo.svg")).read().strip()
LOGO = LOGO.replace('class="marca"', 'class="logo"').replace('aria-label="Alma"', 'aria-hidden="true"')

def e(t): return html.escape(t, quote=False)

def _v(f): return hashlib.md5(open(os.path.join(RAIZ, "src", f), "rb").read()).hexdigest()[:8]

MENU = [("nossas-aulas.html", "Nossas aulas"), ("sobre.html", "Sobre nós"), ("blog.html", "Blog"),
        ("contato.html", "Contato")]

def nav(atual, solida=False):
    itens = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == atual else ""}>{t}</a>' for h, t in MENU) + f'<a href="{LOJA}" target="_blank" rel="noopener">Loja <span class="seta">↗︎</span></a>'
    gav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == atual else ""}>{t}</a>' for h, t in MENU) + f'<a href="{LOJA}" target="_blank" rel="noopener">Loja <span class="seta">↗︎</span></a>'
    return f'''<header class="nav wrap{' solida' if solida else ''}">
  <div class="esq">
    <a class="marca" href="index.html" aria-label="Alma, página inicial">{LOGO}</a>
    <nav class="menu" aria-label="Principal">{itens}</nav>
  </div>
  <a class="btn loja" href="faca-parte.html">Agendar aula</a>
  <button class="abrir" aria-label="Abrir menu" aria-expanded="false" aria-controls="gaveta"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
</header>
<div class="veu" data-fechar></div>
<aside class="gaveta" id="gaveta" aria-label="Menu">
  <div class="topo"><a href="index.html" aria-label="Alma, página inicial">{LOGO.replace('class="logo"','class="logo"')}</a>
    <button class="fechar" data-fechar aria-label="Fechar menu"><svg width="17" height="12" viewBox="0 0 17 12" fill="currentColor"><path fill-rule="evenodd" d="M14.85 6.525 10.16 11.21l.75.75L16.87 6 10.91.04l-.75.75 4.69 4.69H0v1.05h14.85z"/></svg></button></div>
  <nav>{gav}</nav>
  <a class="btn btn-claro loja-m" href="faca-parte.html">Agendar aula</a>
</aside>'''

def comecar_html(extra="", botao=True):
    btn = '<a class="btn btn-preto" href="faca-parte.html">Agendar aula</a>' if botao else ''
    return f'''<section class="comecar wrap" id="comecar">
  <div class="duas intro rev"><h2 class="t2">Sua formação começa agora</h2><div class="direita"><div class="corpo"><p>O primeiro passo é uma aula experimental de uma hora, em que você conhece o atelier e o modo de trabalho. Preencha o formulário e combinamos o dia pelo WhatsApp.</p></div>{btn}</div></div>{extra}
</section>'''
COMECAR = comecar_html()

SETA_EXT = '<svg class="seta-ext" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 18L18 6M8 6h10v10" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'

# Acompanhe + rodapé: mesma estrutura da loja Alma Materiais Artísticos (seções alma-acompanhe e alma-rodape do tema),
# com as informações do Centro de Estudos Visuais.
ACOMPANHE = f'''<section class="acomp wrap" id="novidades" aria-label="Acompanhe o Alma">
  <div class="acomp__grade">
    <div class="acomp__painel acomp__painel--redes">
      <p class="acomp__rot">Acompanhe</p>
      <ul class="acomp__redes" role="list">
        <li><a class="acomp__rede" href="https://www.instagram.com/alma.estudosvisuais/" target="_blank" rel="noopener"><span>Instagram</span>{SETA_EXT}</a></li>
        <li><a class="acomp__rede" href="https://wa.me/5511993196228" target="_blank" rel="noopener"><span>WhatsApp</span>{SETA_EXT}</a></li>
        <li><a class="acomp__rede" href="{LOJA}" target="_blank" rel="noopener"><span>Loja</span>{SETA_EXT}</a></li>
      </ul>
    </div>
    <div class="acomp__painel acomp__painel--news">
      <div class="acomp__topo">
        <p class="acomp__rot">Newsletter</p>
        <h2 class="acomp__titulo">Acompanhe as novidades</h2>
        <p class="acomp__chamada">Workshops, novos textos e a agenda do atelier, por <span class="nobr">e-mail</span>.</p>
      </div>
      <form class="acomp__form" data-form="novidades" novalidate>
        <div class="acomp__campos">
          <label><span class="sr">Nome</span><input class="acomp__input" name="nome" autocomplete="given-name" placeholder="Nome"></label>
          <label><span class="sr">E-mail</span><input class="acomp__input" name="email" type="email" autocomplete="email" placeholder="E-mail" required></label>
        </div>
        <fieldset class="acomp__interesses"><legend class="acomp__legenda">Tenho interesse em</legend>
          <label><input type="checkbox" name="interesse" value="Atelier"><span>Atelier</span></label>
          <label><input type="checkbox" name="interesse" value="Workshops"><span>Workshops</span></label>
          <label><input type="checkbox" name="interesse" value="Jovens Artistas"><span>Jovens Artistas</span></label>
          <label><input type="checkbox" name="interesse" value="Blog"><span>Blog</span></label>
        </fieldset>
        <div class="acomp__fim">
          <button class="acomp__enviar" type="submit">Inscrever</button>
          <p class="acomp__termos">Ao se inscrever você concorda com a nossa <a href="privacidade.html">Política de privacidade</a>.</p>
          <p class="aviso acomp__termos" role="status"></p>
        </div>
      </form>
    </div>
  </div>
</section>'''

INFO = [("index.html", "Início"), ("sobre.html", "Sobre nós"), ("nossas-aulas.html", "Nossas aulas"), ("blog.html", "Blog"),
        ("faca-parte.html", "Aula experimental"), ("contato.html", "Contato"), (APP, "App do aluno"), ("termos.html", "Termos e Condições"), ("privacidade.html", "Privacidade")]
def _ext(h): return ' target="_blank" rel="noopener"' if h.startswith("http") else ""

RODAPE = f'''{ACOMPANHE}
<footer class="rod">
  <div class="wrap rod__in">
    <div class="rod__linha rod__sobre">
      <a class="rod__marca" href="index.html" aria-label="Alma, página inicial">{LOGO}</a>
      <p class="rod__rot">Sobre o Alma</p>
      <p class="rod__sobre-texto">O Alma Centro de Estudos Visuais é um atelier-escola de Artes Visuais em São Caetano do Sul, dedicado à formação, à pesquisa e à experimentação em Artes Visuais. Do atelier nasceu a loja Alma Materiais Artísticos.</p>
      <a class="rod__a rod__mais" href="{LOJA}" target="_blank" rel="noopener">Conheça a loja{SETA_EXT}</a>
    </div>
    <div class="rod__linha">
      <p class="rod__rot">Atendimento</p>
      <div class="rod__lista">
        <a class="rod__a" href="https://wa.me/5511993196228" target="_blank" rel="noopener" aria-label="WhatsApp do atelier, 11 99319-6228">WhatsApp{SETA_EXT}</a>
        <a class="rod__a" href="mailto:contato@almaestudosvisuais.com.br" aria-label="E-mail do atelier, contato@almaestudosvisuais.com.br">E-mail</a>
      </div>
    </div>
    <div class="rod__linha">
      <p class="rod__rot">Endereço</p>
      <div class="rod__lista"><a class="rod__a" href="contato.html">Rua São Paulo, 864<br>São Caetano do Sul – SP, 09530-211</a></div>
    </div>
    <nav class="rod__linha" aria-label="Informações">
      <p class="rod__rot">Informações</p>
      <ul class="rod__info" role="list">{"".join(f'<li><a class="rod__a" href="{h}"{_ext(h)}>{t}{SETA_EXT if h.startswith("http") else ""}</a></li>' for h, t in INFO)}</ul>
    </nav>
    <div class="rod__base">
      <p class="rod__legal">© 2026 Alma Centro de Estudos Visuais, CNPJ 66.843.784/0001-28. Rua São Paulo, 864, São Caetano do Sul – SP, 09530-211. <a class="rod__a" href="mailto:contato@almaestudosvisuais.com.br">contato@almaestudosvisuais.com.br</a></p>
      <a class="rod__topo" href="#" data-topo>Voltar ao topo<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></a>
    </div>
  </div>
</footer>'''

SITE = "https://almaestudosvisuais.com.br"
NEGOCIO = json.dumps({"@context": "https://schema.org", "@type": "EducationalOrganization", "name": "Alma Centro de Estudos Visuais",
  "url": SITE, "logo": SITE + "/img/apple-touch-icon.png", "image": SITE + "/img/hero-inicio.jpg",
  "description": "Atelier-escola de Artes Visuais em São Caetano do Sul: desenho, pintura, gravura, escultura e design.", "telephone": "+55 11 99319-6228",
  "email": "contato@almaestudosvisuais.com.br", "address": {"@type": "PostalAddress", "streetAddress": "Rua São Paulo, 864",
  "addressLocality": "São Caetano do Sul", "addressRegion": "SP", "postalCode": "09530-211", "addressCountry": "BR"},
  "sameAs": ["https://www.instagram.com/alma.estudosvisuais/", LOJA]}, ensure_ascii=False)

def pagina(arquivo, titulo, descricao, corpo, atual=None, solida=False, comecar=True, fim=None, enxuto=False, imagem=None, ld=None):
    og = imagem or "img/hero-inicio.jpg"
    if not og.startswith("http"): og = SITE + "/" + og
    url = SITE + "/" + ("" if arquivo == "index.html" else arquivo[:-5])
    doc = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:image" content="{og}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">{'<script type="application/ld+json">' + NEGOCIO + '</script>' if arquivo == "index.html" else ''}{''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in (ld or []))}
<meta name="theme-color" content="#000000">
<link rel="icon" type="image/png" href="img/favicon-32.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={_v("style.css")}">
</head>
<body{(' class="' + ' '.join(c for c in (("enxuto" if enxuto else ""), ("inicio" if arquivo == "index.html" else "")) if c) + '"') if (enxuto or arquivo == "index.html") else ''}>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
{nav(atual or arquivo, solida)}
<main id="conteudo" tabindex="-1">
{corpo}
{(fim or COMECAR) if comecar else ''}
</main>
{'' if arquivo in ("faca-parte.html", "404.html") else '<div class="barra-cta"><span class="barra-cta__txt">Aula experimental gratuita</span><a class="btn btn-claro" href="faca-parte.html">Agendar aula</a></div>'}
{RODAPE}
<script src="config.js?v={_v("config.js")}"></script>
<script src="site.js?v={_v("site.js")}" defer></script>
</body>
</html>
'''
    # Endereços limpos, sem ".html" (o GitHub Pages serve /sobre a partir de sobre.html)
    doc = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: f'href="./{m.group(1) or ""}"', doc)
    doc = re.sub(r'href="([a-z0-9-]+)\.html', r'href="\1', doc)
    # Sem viúvas: a última palavra de cada parágrafo fica presa à anterior
    doc = re.sub(r'(?<=[^\s>]) ([^\s<>"=]{1,16})(</p>|</dd>)', r'&nbsp;\1\2', doc)
    open(os.path.join(SAIDA, arquivo), "w").write(doc)

def itens(lista, numerar=False):
    cls = "itens itens--num" if numerar else "itens"
    return f'<ol class="{cls}" role="list">' + "".join(
        f'<li class="rev">{f"<span class=\"itens__num\">{i:02d}</span>" if numerar else ""}<div><h3 class="itens__nome">{t}</h3><p class="corpo">{d}</p></div></li>' for i, (t, d) in enumerate(lista, 1)) + '</ol>'

def intro(titulo, texto_html, extra="", tag="h2"):
    corpo = f'<div class="corpo">{texto_html}</div>' if texto_html else ""
    return f'''<div class="duas intro rev"><{tag} class="t2">{titulo}</{tag}><div class="direita">{corpo}{extra}</div></div>'''

FRENTES_TXT = {
  "inicio": [
    ("frente-atelier.jpg", "Nosso atelier", "Formação contínua para adultos. O aluno começa pelo currículo básico e, aos poucos, desenvolve o olhar e o trabalho nos meios que escolher."),
    ("frente-jovens.jpg", "Jovens Artistas", "Aulas para crianças e adolescentes, com a base do atelier adaptada a cada idade. O foco está em aprender a observar e em formar, desde cedo, um repertório próprio."),
    ("frente-extensao.jpg", "Workshops", "Encontros abertos, em diferentes épocas do ano, para quem quer experimentar a prática artística fora do curso regular."),
  ],
  "aulas": [
    ("frente-atelier.jpg", "Nosso atelier", "Formação contínua para adultos. O aluno começa pelo currículo básico e, aos poucos, desenvolve o olhar e o trabalho nos meios que escolher."),
    ("frente-jovens.jpg", "Jovens Artistas", "Aulas para crianças e adolescentes, com a base do atelier adaptada a cada idade. O foco está em aprender a observar e em formar, desde cedo, um repertório próprio."),
    ("frente-extensao.jpg", "Workshops", "Encontros abertos, em diferentes épocas do ano, para quem quer experimentar a prática artística fora do curso regular."),
  ],
}
FRENTE_LINK = {"Nosso atelier": "nossas-aulas.html#frentes", "Jovens Artistas": "nossas-aulas.html#frentes", "Workshops": "nossas-aulas.html#frentes"}

def lista(itens): return "".join(f"<p><strong>{t}.</strong> {d}</p>" for t, d in itens)

PERCURSO = [("Aula experimental", "Uma hora no atelier, em um dia combinado, para conhecer o espaço e o modo como trabalhamos."),
            ("Currículo básico", "Desenho e Plástica, o mesmo começo para todos, com ou sem experiência."),
            ("Formação contínua", "Depois do currículo básico, o aluno escolhe o seu material — aquarela, guache, acrílica, óleo, escultura ou gravura — e se aprofunda nele pelo tempo que quiser.")]
INGRESSO = [("Agendamento", "Respondemos pelo WhatsApp com os horários disponíveis e combinamos a data da sua aula."),
            ("Aula experimental", "Uma hora no atelier, em um dia combinado, para conhecer o espaço e o modo como estudamos e conversar sobre o que você pretende estudar."),
            ("Matrícula", "Se decidir continuar, definimos a frequência semanal, os dias fixos e o início do currículo básico de Desenho e Plástica.")]

# Vídeo "Como são nossas aulas": img/percurso.mp4 (hoje um vídeo vazio, só para ocupar o lugar; troque pelo vídeo final).
# Enquanto não existir, aparece a foto escurecida com "Em breve", no mesmo padrão dos cartões.
def video_percurso():
    capa = "img/hero-inicio.jpg"
    # Só entra quando houver o vídeo de verdade (o arquivo atual é um vídeo vazio, de poucos KB)
    v = os.path.join(RAIZ, "img", "percurso.mp4")
    if not os.path.exists(v) or os.path.getsize(v) < 200_000: return ""
    if True:
        return f'''<div class="larga video apos-cab rev"><video src="img/percurso.mp4" controls playsinline preload="metadata"></video></div>'''
    return f'''<div class="larga video video--breve apos-cab rev"><img src="{capa}" alt="" loading="lazy"><span class="selo-foto">Em breve</span></div>'''

def frentes(qual, so_breve=False):
    def cartao(img, t, d):
        chave = "jovens" if t == "Jovens Artistas" else "extensao"
        if t == "Nosso atelier":
            lk = "#percurso" if qual == "aulas" else FRENTE_LINK[t]
            return f'''<div class="frente rev"><a class="foto" href="{lk}" aria-label="{t}"><img src="img/{img}" alt="" loading="lazy"></a>
<div class="txt"><h3 class="t3"><a href="{lk}">{t}</a></h3><p class="corpo">{d}</p></div>
<div class="acao"><a class="btn btn-preto" href="faca-parte.html">Agendar aula</a></div></div>'''
        return f'''<div class="frente frente--breve rev"><div class="foto"><img src="img/{img}" alt="" loading="lazy"><span class="selo-foto">Em breve</span></div>
<div class="txt"><h3 class="t3">{t}</h3><p class="corpo">{d}</p></div>
<div class="acao"><a class="btn btn-preto" href="#novidades" data-interesse="{t}">Avise-me quando abrir</a></div></div>'''
    lista = [c for c in FRENTES_TXT[qual] if not (so_breve and c[1] == "Nosso atelier")]
    if so_breve:
        return "".join(cartao(*c) for c in lista)
    return '<div class="tres">' + "".join(cartao(*c) for c in lista) + '</div>'

EDUCACAO = f'''<section class="secao wrap" id="educacao">
  {intro("Educação", "<p>A formação no Alma acontece em três segmentos: nosso Atelier, espaço de trabalho e formação do pensamento artístico; Jovens Artistas, segmento de iniciação da percepção visual para crianças e adolescentes; e Workshops, que levam a prática visual para além do espaço interno do Atelier.</p>")}
  <div class="apos-cab">{frentes("inicio")}</div>
  <hr class="filete">
</section>'''

# Capa atual da home da loja (mesma imagem, servida pelo CDN da Shopify), para o site e a loja se corresponderem
LOJA_CAPA = "https://cdn.shopify.com/s/files/1/0779/9416/4362/files/charcoal_texture_adjustment_54005_Nano_Banana_21.png?v=1794352933&width=2000"

LOJA_SEC = f'''<section class="secao wrap" id="loja">
  {intro("Loja", "<p>Curadoria de materiais artísticos feita a partir da prática de atelier. O Alma Materiais Artísticos reúne uma seleção de meios abrasivos e fluidos, papéis, pincéis e instrumentos escolhidos criteriosamente por sua qualidade técnica, consistência de uso e adequação ao trabalho de artistas, estudantes e processos manuais.</p>",
         f'<a class="btn btn-preto" href="{LOJA}" target="_blank" rel="noopener">Loja <span class="seta">↗︎</span></a>')}
  <a class="larga rev apos-cab" href="{LOJA}" target="_blank" rel="noopener" style="display:block" aria-label="Ir para a loja"><img src="{LOJA_CAPA}" alt="Frascos, tubos e ferramentas de atelier sobre fundo escuro, a capa da loja Alma Materiais Artísticos" loading="lazy"></a>
  <hr class="filete">
</section>'''

# ---------------- Textos do blog ----------------
# Cada texto: um arquivo em textos/<slug>.md (markdown simples) e uma entrada aqui. O mais recente primeiro.
TEXTOS = [
    {"slug": "pentimento", "img": "pentimento-leonardo-reflectografia.jpg", "tag": "História da Arte", "data": "2026-12-08", "data_txt": "8 dez 2026", "titulo": "Pentimento", "subtitulo": "O arrependimento do pintor e o que ele revela sobre a pintura", "resumo": "De Leonardo a Sargent, as mudanças que os pintores fizeram durante o trabalho, como elas reaparecem com o tempo e nos exames técnicos, e o que ensinam sobre o processo de uma obra."},
  {"slug": "nietzsche-e-a-arte", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Eh_Vorwort.JPG?width=2000", "capa": "capa-manuscrito", "tag": "Teoria da Arte",
   "data": "2026-12-08", "data_txt": "8 dez 2026",
   "titulo": "Nietzsche e a Arte", "subtitulo": "O apolíneo, o dionisíaco e a Arte como o grande estimulante da vida",
   "resumo": "Do Nascimento da tragédia ao Crepúsculo dos ídolos, como Nietzsche pensou a Arte a partir de duas forças, o apolíneo e o dionisíaco, e por que a considerou uma das forças que tornam a vida possível."},
  {"slug": "bacon-e-a-fotografia", "img": "https://media.tate.org.uk/art/images/work/T/T00/T00226_10.jpg", "capa": "capa-bacon-vangogh", "tag": "História da Arte",
   "data": "2026-12-08", "data_txt": "8 dez 2026",
   "titulo": "Francis Bacon e a fotografia", "subtitulo": "Muybridge, Eisenstein, Velázquez em reprodução e as fotos de jornal que o pintor transformou em pintura",
   "resumo": "Bacon quase nunca pintou diante de um modelo. Trabalhava a partir de fotografias de Muybridge, fotogramas de cinema, reproduções de pinturas, livros de medicina e fotos de amigos. Comparar essas fontes com as pinturas revela onde começa a obra."},
  {"slug": "desenhar-e-dom", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Raphael_-_Studies_of_a_Seated_Female%2C_Child%27s_Head%2C_and_Three_Studies_of_a_Baby_-_1978.37_-_Cleveland_Museum_of_Art.tif?width=1280", "capa": "capa-rafael", "tag": "Mitos da Arte",
   "data": "2026-12-08", "data_txt": "8 dez 2026",
   "titulo": "Desenhar é dom?", "subtitulo": "O que os mestres, os tratados e as pesquisas dizem sobre talento e aprendizado",
   "resumo": "Da oficina de Cennini às cópias de Leonardo e Michelangelo e às pesquisas recentes sobre o aprendizado do desenho, por que a ideia de que quem não nasceu sabendo não aprende a desenhar não se sustenta."},
  {"slug": "van-gogh-era-louco", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Vincent_van_Gogh_-_Almond_blossom_-_Google_Art_Project.jpg?width=2000", "tag": "Mitos da Arte",
   "data": "2026-12-08", "data_txt": "8 dez 2026",
   "titulo": "Van Gogh era louco?", "subtitulo": "O que as cartas, os médicos e as pinturas dizem sobre o pintor e a sua doença",
   "resumo": "Van Gogh adoeceu gravemente, mas não pintava durante as crises. As cartas, os registros médicos e as pesquisas recentes desmontam o mito do gênio louco e revelam um pintor de estudo, método e trabalho diário."},
  {"slug": "a-necessidade-unica-senhora-da-arte", "img": "capa-wagner-akademiestrasse.jpg", "tag": "História da Arte",
   "data": "2026-12-03", "data_txt": "3 dez 2026",
   "titulo": "A necessidade, única senhora da Arte", "subtitulo": "Otto Wagner e a invenção da arquitetura moderna em Viena",
   "resumo": "Do historicismo da Ringstrasse à Caixa Econômica Postal e à igreja de Steinhof, como Otto Wagner defendeu que a forma nasce da função, construiu uma cidade inteira e formou, isolado em Viena, uma geração de arquitetos modernos."},
  {"slug": "as-lousas-de-beuys", "img": "https://content.ngv.vic.gov.au/col-images/api/EXHI004608/1280", "tag": "História da Arte",
   "data": "2026-12-02", "data_txt": "2 dez 2026",
   "titulo": "As lousas de Joseph Beuys", "subtitulo": "O ensino como obra de Arte",
   "resumo": "Das lousas da Tate em 1972 às cem lousas de Richtkräfte, das lavadas em Kassel às de Das Kapital Raum, como Beuys transformou o giz diante do público em escultura e o ensino em obra."},
  {"slug": "da-casa-de-pedra-ao-templo-de-kosovo", "img": "capa-templo-kosovo-desenho.jpg", "tag": "História da Arte",
   "data": "2026-12-02", "data_txt": "2 dez 2026",
   "titulo": "Da casa de pedra ao Templo de Kosovo", "subtitulo": "Ivan Meštrović e a escultura como memória de um povo",
   "resumo": "Do pai que lhe ensinou as letras gravando-as na pedra ao templo que nunca foi construído, como Meštrović fez da escultura um lugar para guardar a memória de um povo e pôs no centro dela o cantor cego da gusla."},
  {"slug": "ser-humano-integral", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/L%C3%A1szl%C3%B3_Moholy-Nagy,_K_VII,_1922_(tate_modern).jpg?width=1600", "tag": "Teoria da Arte",
   "data": "2026-12-02", "data_txt": "2 dez 2026",
   "titulo": "O ser humano integral", "subtitulo": "Moholy-Nagy e a Arte como educação dos sentidos",
   "resumo": "Em Vision in Motion, Moholy-Nagy descreve uma civilização que deixou os sentidos sem uso e propõe a Arte como educação do ver, do sentir e do pensar, ao alcance de todos."},
  {"slug": "mascaras-africanas", "img": "capa-mascaras-ngontang.jpg", "tag": "História da Arte",
   "data": "2026-12-02", "data_txt": "2 dez 2026",
   "titulo": "Máscaras africanas", "subtitulo": "Do egungun iorubá à máscara de quatro faces dos fang",
   "resumo": "A partir do egungun, das máscaras Gelede, da máscara de quatro faces dos fang, da akua'ba e das ibeji, como essas tradições tornam presente quem não está, por que poucas marcas bastam para formar um rosto e por que uma máscara só está completa quando é dançada."},
  {"slug": "as-seis-leis-de-xie-he", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Liang_Kai_-_Li_Bai_Strolling.jpg?width=1600", "tag": "Teoria da Arte",
   "data": "2026-12-01", "data_txt": "1 dez 2026",
   "titulo": "As seis leis de Xie He", "subtitulo": "O que um tratado chinês do século V ensina sobre desenhar",
   "resumo": "As seis leis da pintura reunidas por Xie He no século V, do ritmo e dos ossos do pincel à composição pensada num só ato e ao método de Guo Xi antes de pintar, e como Vernon Blake construiu a partir delas o seu ensino de desenho."},
  {"slug": "estrutura-subestrutura-superestrutura", "img": "smith-estrela-antimonio.jpg", "tag": "Teoria da Arte",
   "data": "2026-12-01", "data_txt": "1 dez 2026",
   "titulo": "Estrutura, subestrutura, superestrutura", "subtitulo": "Cyril Stanley Smith e as escalas de uma obra",
   "resumo": "A partir de um ensaio da série Vision + Value, de Gyorgy Kepes, como um metalurgista encontrou nos cristais, nas espumas e nas ramificações a mesma relação entre escalas que a pintura e a escultura constroem, e por que as imperfeições de um nível formam a estrutura do nível seguinte."},
  {"slug": "pintura-como-estrutura", "img": "staber-mondrian-estrutura-cinza.jpg", "tag": "Teoria da Arte",
   "data": "2026-11-30", "data_txt": "30 nov 2026",
   "titulo": "Pintura como estrutura", "subtitulo": "Margit Staber e o que sustenta uma pintura",
   "resumo": "A partir de um ensaio da série Vision + Value, de Gyorgy Kepes, o que é a estrutura de uma pintura, da perspectiva renascentista a Klee, Mondrian e Max Bill, e por que direção, peso, ritmo e tensão são as qualidades com que descrevemos qualquer obra."},
  {"slug": "fazer-conhecer-exprimir", "img": "capa-atlas-prisioneiro.jpg", "tag": "Teoria da Arte",
   "data": "2026-11-30", "data_txt": "30 nov 2026",
   "titulo": "Fazer, conhecer, exprimir", "subtitulo": "Luigi Pareyson e as três definições da Arte",
   "resumo": "Para Luigi Pareyson, as definições de Arte se reduzem a três, o fazer, o conhecer e o exprimir. Como ele examina cada uma e por que sua resposta, a formatividade, parte do trabalho de dar forma."},
  {"slug": "como-se-faz-um-afresco", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Triumph-Death-Buffalmacco-Pisa-after-restoration.jpg?width=1600", "tag": "História da Arte",
   "data": "2026-11-17", "data_txt": "17 nov 2026",
   "titulo": "Como se pinta um afresco", "subtitulo": "Da preparação da parede ao Desenho escondido sob a cor",
   "resumo": "Como a cal fixa a cor, por que o trabalho era dividido em jornadas e o que os restauradores encontraram sob os afrescos de Pisa."},
  {"slug": "zizek-arte-contemporanea", "img": "capa-embaixadores-caveira.jpg", "capa": "capa-caveira", "tag": "Teoria da Arte",
   "data": "2026-11-16", "data_txt": "16 nov 2026",
   "titulo": "Žižek e o lugar vazio da Arte", "subtitulo": "O que o filósofo esloveno vê, e critica, na Arte contemporânea",
   "resumo": "Do mictório de Duchamp à caveira de Holbein, a leitura de Žižek sobre por que a Arte contemporânea perdeu o lugar que a sustentava."},
  {"slug": "grisalha", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Saint_Jerome_Leonardo_-_image_only_%28Q972196%29.jpg?width=1600", "capa": "capa-jeronimo", "tag": "História da Arte",
   "data": "2026-11-16", "data_txt": "16 nov 2026",
   "titulo": "A base da pintura", "subtitulo": "Grisalha, verdaccio e cor morta na pintura clássica",
   "resumo": "Das Virtudes de Giotto à cor morta de Rembrandt, como os pintores construíam a base da obra em Valor antes das cores definitivas, e o que era de fato o verdaccio."},
  {"slug": "joias-de-liberdade", "img": "capa-joias-penca.jpg", "tag": "História da Arte",
   "data": "2026-11-15", "data_txt": "15 nov 2026",
   "titulo": "Joias de liberdade", "subtitulo": "O ouro e a prata das mulheres negras da Bahia",
   "resumo": "As “joias de crioula”, usadas por mulheres negras na Bahia dos séculos XVIII e XIX, entre o ganho nas ruas, a compra da alforria, a ourivesaria negra e as tradições africanas que sobrevivem na penca de balangandãs."},
  {"slug": "hegel-fim-da-arte", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Jan_Vermeer_-_The_Art_of_Painting_-_Google_Art_Project.jpg?width=1600", "tag": "Teoria da Arte",
   "data": "2026-11-15", "data_txt": "15 nov 2026",
   "titulo": "Hegel e o fim da Arte", "subtitulo": "O que significa dizer que a Arte é, para nós, algo do passado",
   "resumo": "As três formas da Arte, a frase mais citada dos Cursos de Estética e o que Hegel via na pintura holandesa."},
  {"slug": "pinturas-nos-filmes-de-tarkovsky", "img": "capa-tarkovsky-rublev.jpg", "tag": "História da Arte",
   "data": "2026-11-13", "data_txt": "13 nov 2026",
   "titulo": "As pinturas nos filmes de Tarkovsky", "subtitulo": "Bruegel, Leonardo e os ícones de Rublev no cinema de Andrei Tarkovsky",
   "resumo": "Bruegel em Solaris, Leonardo em O espelho e em O sacrifício, os ícones em Andrei Rublev. O que Tarkovsky buscava ao inserir pinturas em seus filmes e como a câmera as devolve ao tempo."},
  {"slug": "caracois-e-cavaleiros", "img": "capa-caracol-gorleston.jpg", "tag": "História da Arte",
   "data": "2026-11-13", "data_txt": "13 nov 2026",
   "titulo": "Os caracóis que lutam contra cavaleiros", "subtitulo": "O humor nas margens dos manuscritos medievais",
   "resumo": "Cavaleiros diante de caracóis gigantes, raposas pregando a gansos. Como eram feitas as margens dos manuscritos medievais, o que essas figuras podem significar e o que revelam sobre a ilustração medieval."},
  {"slug": "a-cor-das-esculturas", "img": "capa-olhos-met-v2.jpg", "tag": "História da Arte",
   "data": "2026-11-13", "data_txt": "13 nov 2026",
   "titulo": "A cor das esculturas", "subtitulo": "O mito do mármore branco na escultura grega",
   "resumo": "O mármore branco que associamos ao clássico é um engano. Como as esculturas gregas perderam suas cores, de onde veio o ideal branco e o que a ciência revelou."},
  {"slug": "ma", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Hasegawa_Tohaku_-_Pine_Trees_%28Sh%C5%8Drin-zu_by%C5%8Dbu%29_-_right_hand_screen.jpg?width=1600", "tag": "Teoria da Arte",
   "data": "2026-11-13", "data_txt": "13 nov 2026",
   "titulo": "Ma", "subtitulo": "O intervalo na pintura da China e do Japão",
   "resumo": "Do vazio nas paisagens chinesas ao ma japonês e ao yohaku de Lee Ufan, como o intervalo deixa de ser sobra e passa a construir a obra."},
  {"slug": "historia-da-tinta-a-oleo", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Detail_of_Christs_Globe_from_the_Westminster_Retable.jpg", "tag": "História da Arte",
   "data": "2026-11-13", "data_txt": "13 nov 2026",
   "titulo": "A história da tinta a óleo", "subtitulo": "Do aglutinante medieval à tinta industrial",
   "resumo": "Da têmpera a ovo ao tubo de Van Gogh, como o óleo mudou a maneira de construir a Luz, o suporte e a superfície da pintura."},
  {"slug": "objetos-feitos-pela-humanidade", "img": "capa-objeto-feito-a-mao.jpg", "tag": "Teoria da Arte", "serie": "Leituras de atelier",
   "data": "2026-11-12", "data_txt": "12 nov 2026",
   "titulo": "Objetos feitos pela humanidade", "subtitulo": "Gillo Dorfles e o impulso de criar objetos",
   "resumo": "Tradução comentada da abertura de The Man-Made Object, em que Gillo Dorfles trata o objeto como extensão humana, entre a função e o aspecto que a resume."},
  {"slug": "kathe-kollwitz", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Kathe_Kollwitz_-_Self-portrait_NGA_1943.3.5217.jpg?width=1600", "capa": "capa-topo", "tag": "História da Arte",
   "data": "2026-11-12", "data_txt": "12 nov 2026",
   "titulo": "Käthe Kollwitz", "subtitulo": "O Desenho como ofício e testemunho",
   "resumo": "Da gravura dos tecelões aos cartazes contra a guerra, como Kollwitz fez da expressão uma questão de ofício."},
  {"slug": "disegno", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/Studies_for_the_Libyan_Sibyl_(recto);_Studies_for_the_Libyan_Sibyl_and_a_small_Sketch_for_a_Seated_Figure_(verso)_MET_DP826907.jpg?width=1600", "capa": "capa-sibila", "tag": "História da Arte",
   "data": "2026-11-12", "data_txt": "12 nov 2026",
   "titulo": "Disegno", "subtitulo": "O Desenho enquanto pensamento no Renascimento",
   "resumo": "De Cennini a Zuccaro, como o Renascimento fez do Desenho o fundamento comum da pintura, da escultura e da arquitetura."},
  {"slug": "curso-preliminar", "img": "capa-bauhaus-dessau.jpg", "tag": "História da Arte",
   "data": "2026-11-12", "data_txt": "12 nov 2026",
   "titulo": "O curso preliminar", "subtitulo": "Itten, Moholy-Nagy, Albers e o começo de uma formação",
   "resumo": "Como a Bauhaus começava a formar seus alunos pelos sentidos, pelos materiais e pelas relações entre as Formas, e não pela cópia."},
  {"slug": "movimento", "img": "https://commons.wikimedia.org/wiki/Special:FilePath/The_Horse_in_Motion_high_res.jpg?width=1280", "capa": "capa-muybridge", "tag": "Percepção Visual",
   "data": "2026-11-12", "data_txt": "12 nov 2026",
   "titulo": "Movimento", "subtitulo": "Como a obra imóvel conduz o olhar",
   "resumo": "Movimento físico e movimento óptico, tensão dirigida e o percurso do olhar. O que Arnheim ensina sobre a dinâmica nas obras que não se movem."},
  {"slug": "perceber-e-formar", "img": "capa-figura-fundo.svg", "tag": "Percepção Visual", "serie": "Leituras de atelier",
   "data": "2026-11-12", "data_txt": "12 nov 2026",
   "titulo": "Perceber é formar", "subtitulo": "Gyorgy Kepes e a Educação da Visão",
   "resumo": "Tradução comentada de um trecho de Gyorgy Kepes sobre a visão como processo formativo, e o que ele ensina sobre o Desenho."},
]
SERIE_TXT = {"Leituras de atelier": "Este texto integra Leituras de atelier, série que apresenta, por meio de trechos traduzidos e comentados, os fundamentos teóricos trabalhados nas aulas do Alma."}

def _inline(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    return t

FIM = {"Referências", "Referência", "Bibliografia complementar", "Para ler mais", "Sobre o autor e o livro"}

def markdown(txt):
    """Markdown mínimo: ## / ### títulos, listas com '- ', parágrafos, **negrito**, *itálico*.
    Linhas que começam com '<' passam como HTML."""
    out, par, lst = [], [], []
    def fecha():
        if par: out.append('<p>' + _inline(' '.join(par)) + '</p>'); par.clear()
        if lst: out.append('<ul>' + ''.join(f'<li>{_inline(i)}</li>' for i in lst) + '</ul>'); lst.clear()
    for linha in txt.splitlines():
        l = linha.strip()
        if not l: fecha(); continue
        if l.startswith('<'): fecha(); out.append(l); continue
        if l.startswith('### '): fecha(); out.append(f'<h3>{_inline(l[4:])}</h3>'); continue
        if l.startswith('## '):
            fecha(); cls = ' class="fim"' if l[3:].strip() in FIM else ''
            out.append(f'<h2{cls}>{_inline(l[3:])}</h2>'); continue
        if l.startswith('- '):
            if par: fecha()
            lst.append(l[2:]); continue
        if lst: fecha()
        par.append(l)
    fecha()
    return '\n'.join(out)

# ---------------- Apêndice dos posts: padrão único para todo o blog ----------------
# Ordem fixa: Sobre o autor, Glossário, Referências, Para ler mais. Os títulos antigos dos textos são normalizados.
APX_NOMES = {"Sobre o autor e o livro": "Sobre o autor", "Sobre o autor": "Sobre o autor", "Glossário": "Glossário",
             "Referências": "Referências", "Referência": "Referências", "Bibliografia complementar": "Para ler mais", "Para ler mais": "Para ler mais"}
APX_ORDEM = ["Sobre o autor", "Glossário", "Referências", "Para ler mais"]

def separar_apendice(md):
    corpo, secoes, atual = [], {}, None
    for linha in md.splitlines():
        m = re.match(r"^#{2,3} +(.+?)\s*$", linha)
        if m and m.group(1) in APX_NOMES:
            atual = APX_NOMES[m.group(1)]; secoes.setdefault(atual, []); continue
        (secoes[atual] if atual else corpo).append(linha)
    return "\n".join(corpo), {k: "\n".join(v).strip() for k, v in secoes.items()}

# Padrão do blog: Referências só traz fontes; explicação de termo vai no Glossário e aparece no texto ao passar o mouse.
# Cada item: **Termo.** Definição. Quando a forma no texto é outra: **Termo {forma no texto}.** Definição.
def ler_glossario(md):
    """Lista em ordem alfabética de (termo, definição, forma procurada no texto)."""
    itens = []
    for m in re.finditer(r"^\*\*(.+?)\.\*\*\s+(.+)$", md, re.M):
        t = re.match(r"(.+?)(?:\s*\{(.+)\})?$", m.group(1).strip())
        itens.append((t.group(1), m.group(2).strip(), t.group(2) or t.group(1)))
    chave = lambda i: unicodedata.normalize("NFKD", i[0]).encode("ascii", "ignore").decode().lower()
    return sorted(itens, key=chave)

def render_apendice(secoes):
    partes = []
    for nome in APX_ORDEM:
        md = secoes.get(nome)
        if not md: continue
        if nome == "Glossário":
            itens = ler_glossario(md)
            html_ = '<dl class="apx-glossario">' + "".join(f'<div><dt>{_inline(t)}</dt><dd>{_inline(d)}</dd></div>' for t, d, _ in itens) + '</dl>'
        elif nome == "Referências":
            notas = re.findall(r'<p id="nota-(\d+)"><a href="#ref-\d+">\d+</a>\.?\s*(.*?)</p>', md, re.S)
            if notas:
                html_ = '<ol class="apx-refs">' + "".join(f'<li id="nota-{n}"><a class="apx-refs__n" href="#ref-{n}" aria-label="Voltar ao texto, nota {n}">{n}</a><div>{t.strip()}</div></li>' for n, t in notas) + '</ol>'
            else:
                itens = [l.strip()[2:] if l.strip().startswith("- ") else l.strip() for l in md.splitlines() if l.strip()]
                html_ = '<ol class="apx-refs apx-refs--sem-num">' + "".join(f'<li><div>{_inline(i)}</div></li>' for i in itens) + '</ol>'
        elif nome == "Para ler mais":
            itens = [l.strip()[2:] for l in md.splitlines() if l.strip().startswith("- ")]
            html_ = '<ul class="apx-leituras">' + "".join(f'<li>{_inline(i)}</li>' for i in itens) + '</ul>'
        else:
            html_ = '<div class="apx-texto">' + markdown(md) + '</div>'
        partes.append(f'<section class="apx-secao"><h2 class="apx-titulo">{nome}</h2>{html_}</section>')
    return f'<div class="apendice">{"".join(partes)}</div>' if partes else ""

def marcar_termos(corpo_html, glossario):
    """Primeira ocorrência de cada termo do glossário no texto corrido vira um termo com a definição ao passar o mouse ou tocar."""
    if not glossario: return corpo_html
    feitos = set()
    def nos_paragrafos(m):
        p_html = m.group(0)
        pedacos = re.split(r"(<[^>]+>)", p_html)
        for t, d, forma in glossario:
            if t in feitos: continue
            rx = re.compile(r"(?<![\w-])(" + re.escape(forma) + r")(s|es)?(?![\w-])", re.I)
            for i, ped in enumerate(pedacos):
                if ped.startswith("<") or not ped: continue
                if i > 0 and re.match(r"<a\b|<sup", pedacos[i-1] or ""): continue
                mm = rx.search(ped)
                if mm:
                    definicao = html.escape(re.sub(r"<[^>]+>", "", _inline(d)), quote=False)
                    alvo = mm.group(0)
                    pedacos[i] = ped[:mm.start()] + f'<span class="termo" tabindex="0" role="button" aria-label="{html.escape(alvo)}: ver definição">{alvo}<span class="termo__def" role="tooltip"><strong>{html.escape(t)}.</strong> {definicao}</span></span>' + ped[mm.end():]
                    feitos.add(t); break
        return "".join(pedacos)
    saida = re.sub(r"<p>.*?</p>", nos_paragrafos, corpo_html, flags=re.S)
    for t, _, _ in glossario:
        if t not in feitos: print(f"AVISO: termo do glossário não encontrado no texto: {t}")
    return saida

def src_img(x): return x["img"] if x["img"].startswith("http") else "img/" + x["img"]
def cls_capa(x): return (" " + x["capa"]) if x.get("capa") else ""

def tit_completo(x): return x["titulo"] + (": " + x["subtitulo"] if x.get("subtitulo") else "")

def tempo_leitura(md):
    txt = re.sub(r"<[^>]+>", " ", separar_apendice(md)[0])
    return max(1, round(len(re.findall(r"\w+", txt)) / 200))

_MIN = {}
def minutos(x):
    if x["slug"] not in _MIN:
        _MIN[x["slug"]] = tempo_leitura(open(os.path.join(RAIZ, "textos", x["slug"] + ".md"), encoding="utf-8").read())
    return _MIN[x["slug"]]

def cartao_nota(x):
    return f'''<a class="cartao rev" href="{x["slug"]}.html"><div class="foto{cls_capa(x)}"><img src="{src_img(x)}" alt="" loading="lazy"></div>
<div class="meta"><span class="cat">{x["tag"]}</span><span>{minutos(x)} min de leitura</span></div><h3 class="t3 uma-linha" title="{tit_completo(x)}">{x["titulo"]}</h3></a>'''

NOTAS_SEC = f'''<section class="secao wrap" id="notas">
  {intro("Blog", "<p>Textos sobre percepção, técnica, História da Arte e pensamento artístico. São as questões que aparecem no dia a dia do atelier, desenvolvidas com mais tempo.</p>",
         '<a class="btn btn-preto" href="blog.html">Ver todos</a>')}
  <div class="tres apos-cab">''' + "".join(cartao_nota(x) for x in TEXTOS[:3]) + '''</div>
</section>'''


# ---------------- Continue no Alma ----------------
# Nas páginas internas, os caminhos para o resto do site vêm num único bloco compacto de cartões,
# separado do conteúdo da página por um filete preto. Os blocos grandes (Educação, Loja, Notas) ficam só no Início.
def continuar(excluir=("sobre",), titulo="Continue no Alma"):
    ult = TEXTOS[0]
    itens = [
      ("aulas", "nossas-aulas.html", "img/frente-atelier.jpg", "", "Educação", "Nossas aulas", "O percurso de cada aluno, do currículo básico à pesquisa própria.", False),
      ("blog", "blog.html", src_img(ult), cls_capa(ult), "Textos", "Blog", "Textos sobre percepção visual, técnica, História da Arte e pensamento artístico.", False),
      ("sobre", "sobre.html", "img/sobre-bauhaus.jpg", "", "Sobre nós", "O Alma", "O manifesto, a história do atelier e a direção pedagógica.", False),
      ("loja", LOJA, LOJA_CAPA, "", "Loja", "Alma Materiais Artísticos", "Materiais para desenho, pintura e escultura, escolhidos por quem os usa no atelier.", True),
    ]
    cards = "".join(
      f'''<a class="cartao rev" href="{h}"{' target="_blank" rel="noopener"' if ext else ''}><div class="foto{c}"><img src="{img}" alt="" loading="lazy"></div>
<div class="meta"><span class="cat">{rot}{' <span class="seta">↗︎</span>' if ext else ''}</span></div><h3 class="t3">{t}</h3><p class="corpo">{d}</p></a>'''
      for k, h, img, c, rot, t, d, ext in itens if k not in excluir)
    return f'''<section class="secao wrap continuar" aria-labelledby="continuar-t">
  <h2 class="t3" id="continuar-t">{titulo}</h2>
  <div class="tres apos-cab">{cards}</div>
</section>'''

def card_post(x, extra="", data=False):
    # Cartão de texto: tema, data e tempo de leitura numa linha só; título; resumo em até três linhas
    quando = f'<time datetime="{x["data"]}">{x["data_txt"]}</time>' if data else ""
    return (f'<a class="post rev{extra}" href="{x["slug"]}.html" data-tag="{x["tag"]}">'
            f'<div class="foto{cls_capa(x)}"><img src="{src_img(x)}" alt="" loading="lazy"></div>'
            f'<div class="post__txt"><p class="meta"><span class="cat">{x["tag"]}</span>{quando}<span>{minutos(x)} min de leitura</span></p>'
            f'<h3 class="t3" title="{tit_completo(x)}">{x["titulo"]}</h3>'
            f'<p class="corpo">{x["resumo"]}</p></div></a>')

def card_lido(x):
    return (f'<li><a class="lido" href="{x["slug"]}.html"><div class="foto{cls_capa(x)}"><img src="{src_img(x)}" alt="" loading="lazy"></div>'
            f'<div class="lido__txt"><span class="cat">{x["tag"]}</span><h3 class="t3">{x["titulo"]}</h3></div></a></li>')

def relacionados(x, n=3):
    mesmos = [y for y in TEXTOS if y is not x and y["tag"] == x["tag"]]
    outros = [y for y in TEXTOS if y is not x and y["tag"] != x["tag"]]
    return (mesmos + outros)[:n]

def build():
    if os.path.exists(SAIDA): shutil.rmtree(SAIDA)
    os.makedirs(SAIDA)
    shutil.copytree(os.path.join(RAIZ, "img"), os.path.join(SAIDA, "img"))
    for f in ("style.css", "site.js", "config.js", "CNAME", "404.html"):
        p = os.path.join(RAIZ, "src", f)
        if os.path.exists(p): shutil.copy(p, SAIDA)

    # ---------------- Início ----------------
    pagina("index.html", "Alma Centro de Estudos Visuais | Aulas de Artes Visuais em São Caetano do Sul",
      "Atelier-escola de Artes Visuais em São Caetano do Sul. Aulas de desenho, pintura, gravura, escultura e design para adultos, com ou sem experiência. Aula experimental gratuita.",
      f'''<section class="hero wrap">
  <img src="img/hero-inicio.jpg" alt="Estudantes trabalhando em esculturas num atelier" fetchpriority="high">
  <div class="chamada">
    <div class="hero__txt"><h1 class="t1">Da ideia à Forma.<br>No seu ritmo.</h1></div>
    <div class="botoes"><a class="btn btn-claro" href="faca-parte.html">Agendar aula</a><a class="btn btn-linha" href="nossas-aulas.html">Nossas aulas</a></div>
  </div>
</section>
<section class="faixa wrap">
  <div class="lin">
    <div class="txt rev"><h2 class="t2">Diferentes frentes, um pensamento</h2>
      <p class="corpo">O Alma é um espaço dedicado ao desenvolvimento do pensamento visual e da prática artística, e cada uma de suas frentes parte dessa mesma prática. O Atelier reúne adultos em formação contínua. A loja Alma Materiais Artísticos oferece os materiais que usamos no dia a dia. Os Workshops, em preparação, vão abrir o atelier ao público.</p></div>
    <div class="botoes rev"><a class="btn btn-linha" href="sobre.html">Sobre nós</a></div>
  </div>
</section>
<section class="secao wrap" id="como-funciona">
  {intro("Como funciona", "<p>Aulas coletivas de 3 horas, com acompanhamento individual. Todos começam pela mesma base, com ou sem experiência, e a mensalidade parte de R$ 420 para uma aula por semana.</p>", itens(PERCURSO, numerar=True) + '<div class="botoes apos-itens"><a class="btn btn-preto" href="faca-parte.html">Agendar aula</a><a class="btn btn-linha-escura" href="nossas-aulas.html">Nossas aulas</a></div>')}
</section>
{continuar(titulo="Conheça mais")}''', atual="index.html")

    # ---------------- Sobre ----------------
    # Manifesto: texto do Giancarlo (versão de 16/nov/2026). Quando o vídeo da Cactos existir, salve como img/manifesto.mp4
    # (capa opcional img/manifesto-capa.jpg) que ele entra acima do texto.
    MANIFESTO = [
      # Quebras pensadas: " / " quebra sempre (em todo tamanho de tela); " | " marca onde o verso pode quebrar se faltar espaço.
      # Fora dessas marcas o trecho nunca se divide, e cada verso equilibra as linhas entre as quebras permitidas.
      ["Criamos e recriamos mundos, | visões, valores.", "Superamos realidades | e fundamos outras no lugar.", "Cada criação se ergue | sobre a anterior.", "E assim o mundo | se configurou."],
      ["Vivemos tempos | de aceleração.", "A cada época | entregamos às máquinas | uma parte de nós.", "Primeiro, a força do corpo. / Depois, o cálculo, a memória.", "Agora, | o próprio pensamento.", "Produzimos mais, com menos.", "E tudo o que se constrói | é passageiro."],
      ["Mas olhamos ao redor, / e pouco dessas | grandes mudanças | nos é devolvido.", "Num mundo utilitário, / medido pelo rendimento | e pela velocidade,", "a Arte parece não servir | a fim algum.", "Como o amor. | Como uma boa conversa.", "Mas tudo aquilo | que é um fim em si mesmo / dá sentido a todo o resto."],
      ["E quando olhamos para trás | com saudosismo, / os grandes nomes do passado / parecem distantes | de quem somos, / como se criar | fosse um dom extinto."],
      ["E, no entanto, / nunca o passado | esteve tão presente.", "Nunca pudemos aprender | tanto com ele."],
      ["Ainda assim, | perdemos a confiança | na própria percepção.", "Justamente aquilo | que nos torna tão humanos."],
      ["Mas a força | que configurou o mundo | segue em nós. / À espera de movimento.", "Pede que voltemos | a confiar no que percebemos,", "nos sentidos | ao nosso alcance."],
      ["Criar se aprende.", "Com fundamento, | com prática, com convívio."],
      ["O Alma é um atelier dedicado | ao pensamento visual.", "Um espaço que desperta | algo que já é nosso."],
      ["Recusamos | a aceleração desenfreada, | a repetição do mesmo, / a padronização das coisas | e do pensamento.", "Recusamos, | com a mesma firmeza, / a expressão gratuita, | esvaziada de sentido."],
      ["Criamos para atravessar | as barreiras do tempo."],
      ["E para isso | buscamos pares.", "Pessoas de trajetórias | e repertórios diferentes. / Lado a lado.", "Em diálogo, | por um propósito comum."],
      ["O espírito do nosso tempo | se constrói em comunhão.", "Por isso fazemos | do atelier o lugar / onde essa força | ganha movimento."],
    ]
    if os.path.exists(os.path.join(RAIZ, "img", "manifesto.mp4")):
        capa = ' poster="img/manifesto-capa.jpg"' if os.path.exists(os.path.join(RAIZ, "img", "manifesto-capa.jpg")) else ""
        VIDEO_MANIFESTO = f'<div class="larga video manifesto-video rev"><video src="img/manifesto.mp4"{capa} controls playsinline preload="metadata"></video></div>'
    else:
        VIDEO_MANIFESTO = ""
    # Manifesto em versos: cada linha de sentido é um bloco; os trechos entre " | " não se dividem
    def _verso(v):
        return "".join('<span class="verso">' + " ".join(f'<span class="vtrecho">{t.strip()}</span>' for t in linha.split(" | ")) + "</span>"
                       for linha in v.split(" / "))
    _est = ['<p class="versos">' + "".join(_verso(x) for x in v) + "</p>" for v in
      [["Nossa natureza é criadora."] + MANIFESTO[0]] + MANIFESTO[1:] + [["A vida que queremos viver | ainda está por ser criada.", "E nossa natureza é criadora."]]]
    # Os trechos passam para o lado, um por vez; as estrofes curtas vão em pares
    assert len(_est) == 14, "o manifesto mudou: rever os pares de MOMENTOS"
    MOMENTOS = [[0], [1], [2], [3], [4, 5], [6], [7, 8], [9], [10, 11], [12, 13]]
    momentos = "".join('<div class="momento">' + "".join(_est[k] for k in m) + "</div>" for m in MOMENTOS)
    HISTORIA = ("<p>O Alma começou como o atelier de Giancarlo Avantaggiato, em São Caetano do Sul, onde ele desenvolvia o próprio trabalho de pintura e escultura. Pouco depois, uma colega passou a dividir o espaço para conduzir uma prática de desenho, e as primeiras aulas surgiram desse convívio. As turmas cresceram, e o atelier foi ganhando a forma de uma escola sem deixar de ser um lugar de produção.</p>"
      "<p>Nosso modo de ensinar se apoia no que o ensino de Arte construiu ao longo de sua história e o traz para o presente. A formação começa pelo desenvolvimento da percepção e acompanha o processo de cada aluno na construção de sua expressão, com cada material e suporte. Todos passam pela mesma base de Desenho e Plástica e, depois, seguem caminhos próprios, lado a lado com pessoas em diferentes momentos de seu percurso.</p>"
      "<p>Com o tempo, o atelier passou a ser também um lugar de estudo para além das aulas, com sessões de modelo vivo, encontros de História da Arte e visitas a exposições. Da mesma prática nasceu a loja Alma Materiais Artísticos, com os materiais que usamos no dia a dia.</p>")
    DIRECAO = ("<p>Giancarlo Avantaggiato é artista plástico e diretor do Alma. Há mais de treze anos trabalha entre desenho, pintura, colagem e escultura, com mostras individuais e coletivas em diferentes estados do Brasil e escultura pública em São Caetano do Sul.</p>"
      "<p>Sua formação une a prática de atelier e a pesquisa acadêmica. Estuda há doze anos no atelier do artista plástico José Paulo de Latorre e é graduado em Design de Produto e mestre em Arquitetura, Urbanismo e Design pelo Centro Universitário Belas Artes de São Paulo, com a dissertação <em>Da ideia à Forma</em>, sobre o modo como conceitos abstratos ganham existência material.</p>"
      "<p>No Alma, responde pela direção geral e pedagógica e conduz as aulas do atelier, acompanhando o percurso de cada aluno.</p>")
    pagina("sobre.html", "Sobre nós | Alma", "A percepção visual como forma de compreensão do mundo. Conheça o manifesto e a história do Alma.",
      f'''<section class="abertura escura wrap"><h1 class="t1">Sobre nós</h1>
  <p>O Alma é um atelier-escola de Artes Visuais em São Caetano do Sul. Tudo o que fazemos parte da ideia de que toda obra visual nasce da percepção. Antes de sabermos o que estamos vendo, o olhar já relaciona as partes entre si, e o artista trabalha diante dessas relações. Por isso, para nós, aprender a desenhar, a pintar ou a esculpir começa por aprender a ver.</p></section>
<section class="manifesto wrap" id="manifesto">
  <div class="larga rev"><img src="img/sobre-bauhaus.jpg" alt="Fotografia do edifício da Bauhaus em Dessau, com anotações manuscritas" loading="lazy"></div>
  {VIDEO_MANIFESTO}
  <h2 class="t3 manifesto-tit">Manifesto</h2>
  <div class="manifesto-texto" id="manifesto-texto" tabindex="0" role="region" aria-label="Manifesto">{momentos}</div>
  <div class="manifesto-pe" hidden>
    <button type="button" class="manifesto-seta" data-m="-1" aria-label="Trecho anterior"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H4m7-7-7 7 7 7"/></svg></button>
    <button type="button" class="manifesto-seta" data-m="1" aria-label="Próximo trecho"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16m-7-7 7 7-7 7"/></svg></button>
    <div class="manifesto-linha" aria-hidden="true"></div>
    <button class="btn btn-linha manifesto-abrir" type="button" aria-controls="manifesto-texto" aria-expanded="false">Ler o manifesto completo</button>
  </div>
</section>
<section class="secao wrap" id="historia">
  {intro("Nossa história", HISTORIA, '<a class="btn btn-preto" href="nossas-aulas.html">Conheça nossas aulas</a>')}
  <hr class="filete">
</section>
<section class="secao wrap" id="direcao">
  {intro("Direção pedagógica", DIRECAO)}
</section>
{continuar()}''', enxuto=True)

    # ---------------- Nossas aulas ----------------
    FORMACAO = [("Formação Básica e Contínua", "Todo aluno começa pelo mesmo lugar. No Desenho e na Plástica se aprende a observar proporções, espaço e a luz que constrói a forma."),
              ("Diferentes Materiais", "O aluno conhece muitos materiais e aprende o que cada um permite. Depois do currículo básico, escolhe aquele que mais deseja explorar e passa a desenvolver o seu trabalho a partir dele."),
              ("Diferentes Artistas", "O Alma reúne pessoas de trajetórias diferentes. Numa mesma aula, alunos trabalham em materiais e etapas distintas, cada um no seu percurso, e aprendem também uns com os outros. A convivência alimenta o trabalho de cada um.")]
    ENSINO = [("Percepção", "Perceber é organizar. Diante de qualquer coisa, a mente reúne o que vê em direções, formas e relações antes mesmo de nomeá-las. Esse trabalho acontece nos sentidos, mas tem a mesma natureza do raciocínio. Por isso entendemos a percepção como uma forma de inteligência."),
              ("Formação do Pensamento", "Ver já é compreender. Ao organizar o que vê, a pessoa aprende a relacionar a parte com o todo e a perceber quando algo está em tensão ou em equilíbrio. Essa capacidade serve ao trabalho no atelier e a qualquer outra experiência."),
              ("Técnica e Processo", "Cada material pede uma técnica própria, e o domínio dela permite ao artista levar a ideia até a forma."),
              ("Composição", "Compor é organizar as partes de uma obra em relação ao todo. Cada elemento tem movimento, peso e direção, e todos agem uns sobre os outros. Quando essas forças se equilibram, a obra ganha unidade e complexidade.")]
    FAQ = [("Preciso saber desenhar para começar?", "Não. Todos começam pelo currículo básico de Desenho e Plástica, com ou sem experiência anterior."),
           ("Para quem são as aulas?", "As aulas regulares são para adultos, de qualquer idade e em qualquer momento da vida. O programa para crianças e adolescentes, Jovens Artistas, abre em breve."),
           ("Quanto tempo dura o curso?", "Não há prazo de conclusão. Depois do currículo básico, cada aluno permanece o tempo que fizer sentido para o próprio percurso."),
           ("Quanto custa?", "Os valores dependem da frequência. A mensalidade de uma aula por semana é R$ 420, e há também pacotes de 2 ou 3 aulas por mês e aula avulsa. O material não está incluído. Os valores completos são apresentados na aula experimental."),
           ("Como escolho os dias de aula?", "Você escolhe dias fixos na semana, conforme a frequência do seu plano. O dia da aula experimental é combinado pelo WhatsApp."),
           ("O que acontece além das aulas?", "Sessões de modelo vivo, encontros de História da Arte, projetos especiais e visitas a exposições."),
           ("E se eu precisar faltar?", "Basta desmarcar pelo app com pelo menos 1 hora de antecedência. A falta vira uma reposição, que pode ser usada em qualquer dia com vaga.")]
    def acordeao(itens, abrir_primeiro=True):
        return '<div class="acordeao">' + "".join(
            f'<details class="rev"{" open" if (i == 0 and abrir_primeiro) else ""}><summary>{q}</summary><p class="resp">{r}</p></details>' for i, (q, r) in enumerate(itens)) + '</div>'
    # Princípios: mesmo componente da loja (alma-principios): filete no alto, título e descrição, sem numeração
    # Itens na coluna da direita, abaixo do texto: mesma estrutura título à esquerda, conteúdo à direita
    ENSINO_TODOS = [("Percepção Visual", "A visão organiza a relação entre as partes do que está diante de nós, e é a partir dessa estrutura que reconhecemos as coisas. A percepção é, nesse sentido, uma forma de inteligência que opera nos próprios sentidos. No atelier, exercitamos essa inteligência de forma consciente."),
              ("Formação do Pensamento", "A prática desenvolve a intuição, o estudo dos fundamentos forma o intelecto, e os dois se aprofundam mutuamente. Construído ao longo da própria formação, esse pensamento orienta o modo como a pessoa compreende as relações no mundo."),
              ("Processo Formativo", "A formação é um movimento contínuo. Ao formar uma obra, o artista também é formado por ela, e a cada trabalho amplia o repertório com que começa o seguinte. Por isso o aluno passa por diferentes processos antes de se aprofundar naquele que dará direção ao seu trabalho."),
              ("Composição", "Compor é distribuir os elementos de uma obra no plano ou espaço. Cada elemento possui uma dinâmica visual — sua posição, dimensão e direção. A composição ordena essas forças visuais até que a obra alcance unidade, mantendo seu grau de complexidade.")]
    FAQ_AULAS = FAQ[:4] + [("Como funcionam as aulas?", "O atelier é um grupo único. Cada aluno vem em dias fixos da semana, e cada aula dura 3 horas. Na mesma aula trabalham juntos alunos em materiais e etapas diferentes do percurso.")] + FAQ[4:]
    PREPARO = [("jovens", "Jovens Artistas", "Prática artística e percepção visual para crianças e adolescentes."), ("extensao", "Workshops", "Atividades abertas e sazonais, para além do espaço do atelier.")]
    def _aviso(k, t):
        return f'''<form class="avise" data-form="aviso" novalidate><input type="hidden" name="interesse" value="{t}"><label class="sr" for="avise-{k}">Seu e-mail para saber quando {t} abrir</label><input class="campo" id="avise-{k}" name="email" type="email" autocomplete="email" placeholder="Seu e-mail" required><button class="btn btn-preto" type="submit">Avise-me</button></form><p class="aviso" role="status"></p>'''
    ATELIER_FIM = '''<section class="comecar wrap" id="comecar">
  <div class="duas intro rev"><h2 class="t2">Sua formação começa agora</h2>
    <div class="direita preparo__item preparo__item--atelier"><p class="corpo">Formação para adultos, em aulas coletivas com acompanhamento individual. O primeiro passo é uma aula experimental de uma hora, em que você conhece o atelier e o modo de trabalho.</p><div class="preparo__acao"><a class="btn btn-preto" href="faca-parte.html">Agendar aula</a></div></div></div>
</section>'''
    # Ficha das aulas: ficha técnica presa à foto, na coluna da direita; só com dados confirmados
    INFO_AULAS = '<section class="wrap ficha" aria-label="Informações das aulas"><dl>' + "".join(
      f'<div class="ficha__linha rev"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in [
        ("Formato", "Aulas coletivas, com acompanhamento individual"), ("Duração", "3 horas por aula"),
        ("Frequência", "Dias fixos, de uma a três vezes por semana"), ("Mensalidade", "A partir de R$ 420/uma aula por semana")]) + '</dl></section>'
    pagina("nossas-aulas.html", "Aulas de Artes Visuais: desenho, pintura, gravura, escultura e design | Alma, São Caetano do Sul", "Aulas de Artes Visuais para adultos em São Caetano do Sul: desenho, pintura, gravura, escultura, design e outros materiais, com ou sem experiência. Currículo básico, formação contínua e aula experimental gratuita.",
      f'''<section class="abertura escura wrap"><h1 class="t1">Nossas aulas</h1>
  <p>O atelier é um espaço de estudo, trabalho e convivência. As aulas são coletivas, e cada aluno é acompanhado individualmente, no seu ritmo. Todos começam pela mesma base e, com o tempo, cada um encontra os materiais e os temas que quer aprofundar.</p></section>
<section class="aulas-foto">
  <div class="larga rev"><img src="img/hero-inicio.jpg" alt="Alunos trabalhando em esculturas no atelier" loading="lazy"></div>
</section>
{INFO_AULAS}
<section class="secao wrap" id="percurso">
  {intro("O percurso", "<p>" + FORMACAO[0][1] + " Depois, cada um escolhe o seu material e, com o tempo, desenvolve uma pesquisa própria.</p>", itens(PERCURSO, numerar=True))}
  {video_percurso()}
</section>
<section class="secao wrap escuro" id="ensino">
  {intro("Sobre o ensino", "<p>O ensino do Alma se apoia em algumas ideias. Elas estão presentes desde a primeira aula e acompanham o aluno em todo o percurso.</p>")}
  {acordeao(ENSINO_TODOS, abrir_primeiro=False)}
</section>
<section class="secao wrap" id="frentes">
  {intro("Em breve", "<p>Dois programas em preparação. Marque o seu interesse na newsletter e avisamos quando abrirem as inscrições.</p>")}
  <div class="breve-cartoes apos-cab">{frentes("aulas", so_breve=True)}</div>
</section>
<section class="secao wrap" id="faq">
  {intro("Perguntas frequentes", "<p>Outras dúvidas podem ser enviadas pelo WhatsApp ou por e-mail.</p>", acordeao(FAQ_AULAS, abrir_primeiro=False))}
</section>''', fim=ATELIER_FIM,
      ld=[{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ]}])

    # ---------------- Blog ----------------
    TAGS = sorted({x["tag"] for x in TEXTOS})
    N = len(TEXTOS)
    CONT = f"{N} texto publicado" if N == 1 else f"{N} textos publicados"
    pagina("blog.html", "Blog | Alma", "Textos do Alma sobre percepção visual, processos de criação, técnica e história da arte.",
      f'''<section class="abertura abertura--centro escura blog-abertura wrap"><h1 class="t1">Blog</h1>
  <p>Textos sobre percepção, técnica, História da Arte e pensamento artístico. São as questões que aparecem no dia a dia do atelier, desenvolvidas com mais tempo.</p>
  <div class="busca">
    <label for="q">O que você procura?</label>
    <div class="barra"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>
      <input id="q" type="search" placeholder="Buscar por título ou tema" autocomplete="off"></div>
  </div>
  <div class="tags" role="group" aria-label="Filtrar por tema">{"".join(f'<button type="button" aria-pressed="false" data-tag="{t}">{t}</button>' for t in TAGS)}</div>
</section>
<section class="secao wrap lidos-sec" aria-labelledby="lidos-t" hidden>
  <h2 class="t3 sec-tit" id="lidos-t">Mais lidos do mês</h2>
  <ol class="lidos ranking"></ol>
  <script type="application/json" id="blog-dados">{json.dumps({x["slug"]: {"t": x["titulo"], "c": x["tag"], "i": src_img(x), "k": x.get("capa", "")} for x in TEXTOS}, ensure_ascii=False)}</script>
</section>
<section class="secao wrap todos-sec" aria-labelledby="todos-t">
  <h2 class="t3 sec-tit contagem" id="todos-t" data-total="{N}" aria-live="polite">{CONT}</h2>
  <div class="posts">''' + "".join(card_post(x) for x in TEXTOS) + f'''</div>
  <p class="vazio" hidden>Nenhum texto encontrado com esses termos.</p>
  <div class="mais-posts"><button class="btn btn-preto" type="button" hidden>Carregar mais textos</button></div>
</section>
{continuar(excluir=("blog",))}''')

    # ---------------- Textos do blog (uma página por texto) ----------------
    for x in TEXTOS:
        bruto = open(os.path.join(RAIZ, "textos", x["slug"] + ".md"), encoding="utf-8").read()
        texto_md, secoes = separar_apendice(bruto)
        corpo_md = marcar_termos(markdown(texto_md), ler_glossario(secoes.get("Glossário", "")))
        apendice = render_apendice(secoes)
        minutos = tempo_leitura(bruto)
        leia = "".join(card_post(y) for y in relacionados(x))
        nota = f'<p class="artigo-serie">{SERIE_TXT[x["serie"]]}</p>' if x.get("serie") in SERIE_TXT else ""
        pagina(x["slug"] + ".html", f'{x["titulo"]} | Blog do Alma', x["resumo"],
          f'''<article data-leitura="{x["slug"]}">
<div class="wrap artigo-capa"><div class="larga{cls_capa(x)}"><img src="{src_img(x)}" alt="" fetchpriority="high"></div></div>
<header class="wrap artigo-cab">
  <div class="artigo-linha"><span class="pill">{x["tag"]}</span><span>{minutos} min de leitura</span></div>
  <h1 class="t1">{x["titulo"]}</h1>
  <p class="artigo-sub">{x["subtitulo"]}</p>
</header>
<div class="wrap artigo">
  <div class="artigo-corpo">
    {nota}
    {corpo_md}
    <aside class="artigo-chamada" id="newsletter-texto" aria-labelledby="news-t">
      <p class="artigo-chamada__rot">Newsletter</p>
      <h2 class="artigo-chamada__tit" id="news-t">Receba nossos textos todo mês</h2>
      <p class="artigo-chamada__txt">Uma vez por mês, os textos novos do blog e as próximas atividades do Alma no seu e-mail.</p>
      <form class="chamada-form" data-form="novidades" novalidate>
        <input type="hidden" name="interesse" value="Blog">
        <label class="sr" for="news-email">E-mail</label>
        <input class="campo" id="news-email" name="email" type="email" autocomplete="email" placeholder="Seu e-mail" required>
        <button class="btn btn-preto" type="submit">Inscrever</button>
        <p class="aviso chamada-form__aviso" role="status"></p>
      </form>
      <p class="chamada-form__termos">Ao se inscrever você concorda com a nossa <a href="privacidade.html">Política de privacidade</a>.</p>
    </aside>
    {apendice}
    <p class="artigo-volta"><a class="btn btn-preto" href="blog.html">Ver todos os textos</a></p>
  </div>
</div>
</article>
<section class="secao wrap leia-tambem" aria-labelledby="leia-t">
  <h2 class="t3" id="leia-t">Leia também</h2>
  <div class="posts apos-cab">{leia}</div>
</section>''', atual="blog.html", solida=True, comecar=False, enxuto=True, imagem=src_img(x),
          ld=[{"@context": "https://schema.org", "@type": "Article", "headline": x["titulo"], "description": x["resumo"],
               "datePublished": x["data"], "image": src_img(x) if src_img(x).startswith("http") else SITE + "/" + src_img(x),
               "mainEntityOfPage": SITE + "/" + x["slug"], "inLanguage": "pt-BR",
               "author": {"@type": "Organization", "name": "Alma Centro de Estudos Visuais", "url": SITE},
               "publisher": {"@type": "Organization", "name": "Alma Centro de Estudos Visuais", "logo": {"@type": "ImageObject", "url": SITE + "/img/apple-touch-icon.png"}}}])

    # ---------------- Faça Parte ----------------
    def _escolhas(nome, titulo, opcoes, tipo="radio"):
        return (f'<fieldset class="escolhas"><legend>{titulo}</legend><div class="escolhas__op">' +
                "".join(f'<label><input type="{tipo}" name="{nome}" value="{o}"><span>{o}</span></label>' for o in opcoes) +
                '</div></fieldset>')
    PASSOS = "".join(f'<li><span class="passos__n">{i:02d}</span><div><h3 class="passos__t">{t}</h3><p>{x}</p></div></li>' for i, (t, x) in enumerate(INGRESSO, 1))
    pagina("faca-parte.html", "Aula experimental gratuita | Alma", "Agende uma aula experimental gratuita no Alma: conheça o atelier e o modo de trabalho.",
      '''<section class="abertura escura wrap"><h1 class="t1">Aula experimental</h1>
  <p>A aula experimental é gratuita e sem compromisso. Deixe seus dados e combinamos o dia pelo WhatsApp.</p></section>
<section class="secao wrap ingresso-desk" id="ingresso">
  ''' + intro("Como ingressar", "", itens(INGRESSO, numerar=True)) + '''
</section>
<section class="wrap ingresso-mob">
  <div class="acordeao"><details><summary>Como funciona</summary><div class="resp">''' + itens(INGRESSO, numerar=True) + '''</div></details></div>
</section>
<section class="wrap">
  <form class="formulario" data-form="candidatura" novalidate aria-label="Pedido de aula experimental">
    <div class="grade">
      <div class="col">
        <label>Nome<input name="nome" autocomplete="name" required></label>
        <label>E-mail<input name="email" type="email" autocomplete="email" required></label>
        <label>WhatsApp<input name="whatsapp" type="tel" inputmode="numeric" autocomplete="tel-national" data-tel value="011 " placeholder="011 9.0000.0000" maxlength="15" required></label>
      </div>
      <div class="col">
        ''' + _escolhas("experiencia", "Experiência com Arte", ["Nenhuma", "Alguma", "Pratico com frequência"]) + '''
        ''' + _escolhas("interesse", "O que quer estudar", ["Desenho", "Pintura", "Gravura", "Escultura", "Design", "Ainda não sei"], "checkbox") + '''
        ''' + _escolhas("periodo", "Período de preferência", ["Tarde", "Noite", "Sem preferência"]) + '''
        <label><span>Quer contar mais alguma coisa? <span class="opcional">(opcional)</span></span><textarea name="mensagem" rows="3" placeholder="O que procura, dias de preferência, alguma dúvida"></textarea></label>
      </div>
    </div>
    <div class="enviar"><button class="btn btn-preto" type="submit">Agendar aula experimental</button>
      <p class="direto">Respondemos pelo WhatsApp em até 1 dia útil. Prefere falar direto? <a href="https://wa.me/5511993196228" target="_blank" rel="noopener">Chame no WhatsApp <span class="seta">↗︎</span></a></p></div>
    <p class="aviso" role="status"></p>
    <p class="consentimento">Ao enviar, você concorda com a nossa <a href="privacidade.html">Política de privacidade</a>.</p>
  </form>
</section>''', comecar=False, enxuto=True)

    # ---------------- Contato ----------------
    pagina("contato.html", "Contato | Alma, São Caetano do Sul", "Endereço, WhatsApp e e-mail do Alma Centro de Estudos Visuais, em São Caetano do Sul.",
      '''<section class="abertura abertura--centro escura wrap"><h1 class="t1">Contato</h1>
  <p>O Alma fica em São Caetano do Sul, no ABC Paulista. O atendimento acontece de segunda a sábado, e a visita ao atelier pode ser agendada por WhatsApp ou e-mail.</p></section>
<section class="contatos-sec wrap">
  <div class="duas">
    <div class="lista rev">
      <div><h2 class="t3">Endereço</h2><p class="corpo">Rua São Paulo, 864 — São Caetano do Sul, São Paulo. Como não há campainha, basta bater na porta de vidro.</p></div>
      <div><h2 class="t3">WhatsApp</h2><p class="corpo"><a href="https://wa.me/5511993196228" target="_blank" rel="noopener">(11) 99319-6228 <span class="seta">↗︎</span></a>. Para agendar a aula experimental, tirar dúvidas sobre as aulas e pedir informações sobre materiais.</p></div>
      <div><h2 class="t3">E-mail</h2><p class="corpo"><a href="mailto:contato@almaestudosvisuais.com.br">contato@almaestudosvisuais.com.br</a> para o atelier. <a href="mailto:loja@almaestudosvisuais.com.br">loja@almaestudosvisuais.com.br</a> para pedidos e materiais.</p></div>
    </div>
    <div class="mapa-bloco rev"><iframe class="mapa" title="Mapa: Rua São Paulo, 864, São Caetano do Sul" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps?q=Rua%20S%C3%A3o%20Paulo%2C%20864%2C%20S%C3%A3o%20Caetano%20do%20Sul%20-%20SP&output=embed"></iframe>
    <p class="mapa-abrir"><a href="https://www.google.com/maps/search/?api=1&query=Rua%20S%C3%A3o%20Paulo%2C%20864%2C%20S%C3%A3o%20Caetano%20do%20Sul%20-%20SP" target="_blank" rel="noopener">Abrir no Google Maps <span class="seta">↗︎</span></a></p></div>
  </div>
  <hr class="filete">
</section>
<section class="secao wrap">
  ''' + intro("Parcerias", "<p>Trabalhamos com escolas, instituições culturais e coletivos interessados em formação visual continuada. Propostas de residência, oficina fechada e curadoria de material para turmas podem ser enviadas por e-mail ou WhatsApp.</p>",
      '<div class="botoes"><a class="btn btn-preto" href="mailto:contato@almaestudosvisuais.com.br?subject=Parcerias">E-mail</a><a class="btn btn-preto" href="#" data-whatsapp>WhatsApp <span class="seta">↗︎</span></a></div>') + '''
</section>''', enxuto=True)


    # ---------------- Política de privacidade ----------------
    PRIV = [
      ("1. Quem cuida dos seus dados", "<p>O responsável pelos dados pessoais coletados neste site é o Alma Centro de Estudos Visuais, CNPJ 66.843.784/0001-28, Rua São Paulo, 864, São Caetano do Sul – SP, CEP 09530-211.</p><p>Para qualquer dúvida ou pedido sobre os seus dados, escreva para <a href=\"mailto:contato@almaestudosvisuais.com.br\">contato@almaestudosvisuais.com.br</a>.</p>"),
      ("2. Quais dados coletamos", "<p><strong>Os que você nos informa.</strong> No pedido de aula experimental, nome, e-mail, WhatsApp, as escolhas sobre experiência, interesse e período e, se quiser, uma mensagem. Na newsletter, nome, e-mail e os temas que você marcar.</p><p><strong>Os que o site registra durante a visita.</strong> Informações de navegação, como páginas acessadas, tipo de aparelho e navegador, endereço IP e de onde veio o acesso. É o registro comum de qualquer site que mede suas visitas, feito por cookies, como explicado no item 7.</p><p>Não pedimos dados sensíveis, como informações de saúde, religião ou origem étnica.</p>"),
      ("3. Para que usamos", "<p><strong>Para responder ao seu pedido de aula experimental.</strong> Usamos seus dados para entrar em contato, combinar o dia e apresentar as condições das aulas. Esse uso acontece porque você mesmo fez o pedido.</p><p><strong>Para enviar a newsletter.</strong> Só recebe quem se inscreveu, e é possível sair a qualquer momento.</p><p><strong>Para entender como o site é usado.</strong> As informações de navegação nos ajudam a melhorar o site e a saber se nossos anúncios funcionam. Elas são analisadas em conjunto, sem identificar quem é você.</p><p><strong>Para cumprir obrigações legais</strong>, quando a lei exigir que algum registro seja guardado.</p>"),
      ("4. Com quem compartilhamos", "<p>Não vendemos nem repassamos seus dados para que outras empresas os usem. Eles passam apenas pelos serviços que fazem o site funcionar, contratados por nós e obrigados a protegê-los:</p><ul><li>hospedagem do site e armazenamento seguro dos formulários;</li><li>envio de e-mails;</li><li>medição de visitas e de anúncios, pelo Google Analytics e pela Meta;</li><li>recursos incorporados ao site, como o mapa e as fontes.</li></ul><p>Alguns desses serviços mantêm servidores fora do Brasil, com garantias de proteção equivalentes às exigidas aqui. Os dados só seriam informados a autoridades públicas se houvesse exigência legal ou ordem judicial.</p>"),
      ("5. Por quanto tempo guardamos e como protegemos", "<p>Os dados do pedido de aula ficam guardados enquanto forem úteis para o atendimento e por até 2 anos depois do último contato. Os dados da newsletter ficam até você pedir para sair. Depois disso, são apagados.</p><p>O acesso é restrito à equipe do atelier responsável pelo atendimento, as informações trafegam de forma criptografada e o armazenamento segue regras de acesso que impedem consultas não autorizadas.</p>"),
      ("6. Seus direitos", "<p>A Lei Geral de Proteção de Dados garante que você pode, a qualquer momento, saber se temos dados seus e quais são, pedir que sejam corrigidos ou apagados, receber uma cópia, saber com quem foram compartilhados e retirar a autorização que deu, como a inscrição na newsletter.</p><p>Basta escrever para <a href=\"mailto:contato@almaestudosvisuais.com.br\">contato@almaestudosvisuais.com.br</a>. Respondemos em até 15 dias. Se não ficar satisfeito com a resposta, você também pode procurar a Autoridade Nacional de Proteção de Dados (ANPD).</p>"),
      ("7. Cookies", "<p>Cookies são pequenos arquivos que o navegador guarda durante a visita. Usamos os do Google Analytics, para contar visitas, e os da Meta, para medir anúncios. O mapa da página de Contato também pode usar os seus. O site não usa cookies próprios de publicidade.</p><p>Você pode bloquear ou apagar cookies nas configurações do navegador e desativar anúncios personalizados nas suas contas Google e Meta. O site continua funcionando normalmente.</p>"),
      ("8. Crianças e adolescentes", "<p>As aulas oferecidas por este site são para adultos, e não coletamos dados de crianças e adolescentes por aqui. Quando houver programas para esse público, a inscrição será feita com a autorização de um dos pais ou responsável.</p>"),
      ("9. Atualizações", "<p>Esta política pode mudar para acompanhar novos serviços ou mudanças na lei. A data da versão em vigor fica sempre no início da página.</p>"),
    ]
    pagina("privacidade.html", "Política de privacidade | Alma", "Como o Alma Centro de Estudos Visuais coleta, usa e protege os dados pessoais enviados pelo site.",
      '''<section class="abertura abertura--centro escura wrap"><h1 class="t1">Política de privacidade</h1>
  <p>Como o Alma cuida dos dados que você envia por este site, de acordo com a Lei Geral de Proteção de Dados. Versão em vigor desde 7 de dezembro de 2026.</p></section>
''' + ('<section class="secao wrap doc"><div class="doc__corpo">' + "".join(f'<div class="doc__sec"><h2 class="doc__tit">{t}</h2><div class="corpo">{x}</div></div>' for t, x in PRIV) + '</div></section>'), comecar=False, enxuto=True)


    # ---------------- Termos e condições (do atelier, diferentes dos da loja) ----------------
    TERMOS = [
      ("1. Sobre estes termos", "<p>Estes termos valem para o site almaestudosvisuais.com.br e para as aulas do Alma Centro de Estudos Visuais, CNPJ 66.843.784/0001-28, Rua São Paulo, 864, São Caetano do Sul – SP. Ao agendar uma aula experimental ou se matricular, você concorda com eles. As compras na loja Alma Materiais Artísticos seguem os termos próprios da loja.</p>"),
      ("2. Aula experimental", "<p>A aula experimental é gratuita e não cria compromisso de matrícula. Depois do pedido feito pelo site, combinamos o dia pelo WhatsApp. A aula dura uma hora e acontece em um dia combinado, fora do horário das turmas. Nela, você conhece o espaço e o modo como estudamos, e conversamos sobre as aulas, o seu repertório e o que pretende estudar.</p><p>Se não puder comparecer no dia combinado, avise pelo WhatsApp para remarcarmos.</p>"),
      ("3. Matrícula e aulas", "<p>Quem decide continuar escolhe a frequência, de uma a três aulas por semana ou um pacote de aulas no mês, e os dias fixos de aula, de acordo com as vagas disponíveis. Cada aula dura 3 horas, e as turmas acontecem à tarde e à noite.</p><p>O atelier funciona como um grupo único, com acompanhamento individual. Todos começam pelo currículo básico de Desenho e Plástica e, depois, cada aluno escolhe o material em que vai se aprofundar.</p><p>O acompanhamento da agenda, das faltas e das reposições é feito pelo app do aluno.</p>"),
      ("4. Mensalidade e pagamento", "<p>O valor da mensalidade corresponde à frequência escolhida e é apresentado na aula experimental. A mensalidade vence todo mês no dia escolhido pelo aluno, entre os dias 1 e 28, e é paga pelas formas indicadas no app ou combinadas com o atelier.</p><p>Se houver atraso, entramos em contato para conversar e encontrar a melhor solução. Não cobramos multa nem juros.</p>"),
      ("5. Mudanças de frequência, dias e vencimento", "<p>Mudanças de frequência, de dias de aula ou de data de vencimento são pedidas pelo app e passam a valer depois de aprovadas pela direção. Mudanças de dias dependem de vaga no atelier.</p>"),
      ("6. Faltas e reposições", "<p>A aula pode ser desmarcada pelo app com pelo menos 1 hora de antecedência. Cada falta desmarcada vira uma reposição, que pode ser usada em qualquer dia com vaga no atelier. É possível acumular até 8 reposições.</p><p>As reposições valem enquanto a matrícula estiver ativa e não substituem a mensalidade. Faltas sem aviso prévio não geram reposição.</p>"),
      ("7. Recesso de fim de ano", "<p>O atelier faz um recesso de cerca de 15 dias no fim do ano, com as datas avisadas com antecedência pelo app. A mensalidade é cobrada normalmente nesse período, porque o recesso já está considerado no valor das aulas ao longo do ano.</p>"),
      ("8. Pausa e cancelamento", "<p>A matrícula pode ser pausada ou cancelada a qualquer momento, com aviso pelo app ou pelo WhatsApp antes do próximo vencimento. Feito o aviso dentro desse prazo, a mensalidade seguinte não é cobrada, e as aulas já pagas continuam valendo até o fim do período.</p><p>Na pausa, o saldo de reposições não é mantido, e os dias de aula na volta dependem das vagas disponíveis.</p>"),
      ("9. Materiais", "<p>Os materiais são de uso individual e não estão incluídos na mensalidade. O aluno pode usar os que já tem, comprar onde preferir ou na loja <a href=\"https://almamateriaisartisticos.com.br\" target=\"_blank\" rel=\"noopener\">Alma Materiais Artísticos</a>. Na aula experimental e no início do currículo básico, orientamos sobre o que é necessário para cada etapa.</p>"),
      ("10. Convivência no atelier", "<p>O atelier é um espaço de trabalho compartilhado. Pedimos cuidado com os cavaletes, o mobiliário e o trabalho dos colegas, e que cada aluno deixe seu lugar organizado ao fim da aula.</p>"),
      ("11. Trabalhos e imagens", "<p>Os trabalhos produzidos pelos alunos pertencem a eles. O Alma só publica fotos de alunos ou de seus trabalhos com autorização.</p>"),
      ("12. Conteúdo do site", "<p>Os textos do blog são do Alma e podem ser citados com indicação da fonte. As obras reproduzidas nos textos pertencem aos seus autores e acervos e são usadas para fins de estudo e comentário.</p>"),
      ("13. Privacidade", "<p>O cuidado com os dados pessoais enviados pelo site está descrito na <a href=\"privacidade.html\">Política de privacidade</a>.</p>"),
      ("14. Alterações e contato", "<p>Estes termos podem ser atualizados, e a data da versão em vigor fica no início da página. Mudanças que afetem alunos matriculados serão avisadas com antecedência pelo app. Dúvidas podem ser enviadas para <a href=\"mailto:contato@almaestudosvisuais.com.br\">contato@almaestudosvisuais.com.br</a> ou pelo WhatsApp (11) 99319-6228.</p>"),
    ]
    pagina("termos.html", "Termos e condições | Alma", "Termos e condições do site e das aulas do Alma Centro de Estudos Visuais.",
      '''<section class="abertura abertura--centro escura wrap"><h1 class="t1">Termos e condições</h1>
  <p>Como funcionam as aulas do atelier e o uso deste site. Versão em vigor desde 7 de dezembro de 2026.</p></section>
''' + ('<section class="secao wrap doc"><div class="doc__corpo">' + "".join(f'<div class="doc__sec"><h2 class="doc__tit">{t}</h2><div class="corpo">{x}</div></div>' for t, x in TERMOS) + '</div></section>'), comecar=False, enxuto=True)

    pagina("404.html", "Página não encontrada | Alma", "Página não encontrada.",
      '''<section class="abertura abertura--centro escura wrap"><h1 class="t1">Página não encontrada</h1>
      <p>O endereço pode ter mudado ou não existir mais.</p>
      <div class="botoes" style="justify-content:center;margin-top:24px"><a class="btn btn-claro" href="/">Ir para o início</a><a class="btn" href="/blog">Ver o blog</a></div></section>''', comecar=False, enxuto=True)

    # Endereços antigos que mudaram: redireciona para o novo
    for velho, novo in {"a-cor-das-estatuas": "a-cor-das-esculturas"}.items():
        with open(os.path.join(SAIDA, velho + ".html"), "w", encoding="utf-8") as f:
            f.write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Redirecionando</title>'
                    f'<link rel="canonical" href="https://almaestudosvisuais.com.br/{novo}">'
                    f'<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/{novo}">'
                    f'</head><body><a href="/{novo}">Continuar</a></body></html>')

    # 404 servido em qualquer caminho: caminhos relativos partem da raiz
    p404 = os.path.join(SAIDA, "404.html")
    t404 = open(p404, encoding="utf-8").read().replace("<head>", '<head><base href="/">', 1)
    open(p404, "w", encoding="utf-8").write(t404)
    # Sitemap e robots para os buscadores
    import datetime
    hoje = datetime.date.today().isoformat()
    urls = []
    for nome in sorted(os.listdir(SAIDA)):
        if not nome.endswith(".html") or nome == "404.html": continue
        txt = open(os.path.join(SAIDA, nome), encoding="utf-8").read()
        if 'content="noindex"' in txt: continue
        caminho = "" if nome == "index.html" else nome[:-5]
        urls.append(f"<url><loc>{SITE}/{caminho}</loc><lastmod>{hoje}</lastmod></url>")
    with open(os.path.join(SAIDA, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(urls) + "</urlset>")
    with open(os.path.join(SAIDA, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    # Endereços antigos que mudaram de nome: a página velha redireciona para a nova
    REDIRECIONAR = {"o-que-e-a-arte": "fazer-conhecer-exprimir"}
    for velho, novo in REDIRECIONAR.items():
        with open(os.path.join(SAIDA, velho + ".html"), "w", encoding="utf-8") as f:
            f.write(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Redirecionando</title>'
                    f'<link rel="canonical" href="{SITE}/{novo}"><meta name="robots" content="noindex">'
                    f'<meta http-equiv="refresh" content="0; url={novo}"></head>'
                    f'<body><a href="{novo}">Continuar para o texto</a><script>location.replace("{novo}"+location.hash)</script></body></html>')

    print("ok:", sorted(os.listdir(SAIDA)))

if __name__ == "__main__":
    build()
