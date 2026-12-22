(function () {
  var C = window.ALMA_CONFIG || {};

  // Medição: só carrega se o ID estiver preenchido em config.js
  if (C.ga4) {
    var g = document.createElement('script'); g.async = true; g.src = 'https://www.googletagmanager.com/gtag/js?id=' + C.ga4; document.head.appendChild(g);
    window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
    gtag('js', new Date()); gtag('config', C.ga4);
  }
  if (C.metaPixel) {
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', C.metaPixel); fbq('track', 'PageView');
  }
  // Conversões: pedido de aula = lead; newsletter = cadastro
  window.almaConversao = function (tipo) {
    try {
      if (tipo === 'candidatura') { window.gtag && gtag('event', 'generate_lead', { form: 'aula_experimental' }); window.fbq && fbq('track', 'Lead'); }
      if (tipo === 'novidades') { window.gtag && gtag('event', 'sign_up', { method: 'newsletter' }); window.fbq && fbq('track', 'CompleteRegistration'); }
    } catch (e) {}
  };

  // Gaveta (menu no celular)
  var gav = document.getElementById('gaveta'), veu = document.querySelector('.veu'), abrir = document.querySelector('.nav .abrir');
  function menu(on) {
    if (!gav) return;
    gav.classList.toggle('aberta', on); veu.classList.toggle('aberto', on);
    abrir && abrir.setAttribute('aria-expanded', on ? 'true' : 'false');
    document.body.style.overflow = on ? 'hidden' : '';
    if (on) { var f = gav.querySelector('a'); f && f.focus(); } else abrir && abrir.focus();
  }
  abrir && abrir.addEventListener('click', function () { menu(true); });
  document.querySelectorAll('[data-fechar]').forEach(function (b) { b.addEventListener('click', function () { menu(false); }); });
  gav && gav.querySelectorAll('nav a').forEach(function (a) { a.addEventListener('click', function () { menu(false); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && gav && gav.classList.contains('aberta')) menu(false); });

  // Revelar ao rolar
  var rev = document.querySelectorAll('.rev');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    rev.forEach(function (el) { io.observe(el); });
  } else rev.forEach(function (el) { el.classList.add('on'); });

  // WhatsApp do atelier
  document.querySelectorAll('[data-whatsapp]').forEach(function (a) {
    if (C.whatsapp) { a.href = 'https://wa.me/' + C.whatsapp; a.target = '_blank'; a.rel = 'noopener'; }
    else a.href = 'contato';
  });

  // Formulários → Supabase (tabela site_contatos, só inserção)
  function enviar(dados) {
    return fetch(C.url + '/rest/v1/site_contatos', {
      method: 'POST',
      headers: { apikey: C.key, Authorization: 'Bearer ' + C.key, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
      body: JSON.stringify(dados)
    }).then(function (r) { if (!r.ok) throw new Error(r.status); });
  }
  // Cópia por e-mail para a direção: desligada até haver um serviço de envio próprio (o FormSubmit não respondeu)
  function copiarPorEmail() {}
  var OK = {
    whatsapp: 'Recebemos seu número. Vamos chamar você no WhatsApp para combinar a aula experimental.',
    novidades: 'Inscrição feita. Obrigado!',
    candidatura: 'Recebemos seu pedido. Respondemos pelo WhatsApp em até 1 dia útil para combinar a sua aula experimental.',
    aviso: 'Combinado. Avisamos você quando as inscrições abrirem.'
  };
  var ROTULOS = { experiencia: 'Experiência', interesse: 'Interesse', periodo: 'Período' };
  document.querySelectorAll('form[data-form]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var tipo = f.dataset.form, aviso = f.querySelector('.aviso') || f.parentNode.querySelector('.aviso');
      var d = { tipo: tipo, pagina: location.pathname };
      new FormData(f).forEach(function (v, k) { v = String(v).trim(); if (!v) return; d[k] = d[k] ? d[k] + ', ' + v : v; });
      f.querySelectorAll('[aria-invalid]').forEach(function (i) { i.removeAttribute('aria-invalid'); });
      function errado(nome, msg) {
        var campo = f.querySelector('[name="' + nome + '"]');
        if (campo) { campo.setAttribute('aria-invalid', 'true'); campo.focus(); campo.addEventListener('input', function () { campo.removeAttribute('aria-invalid'); }, { once: true }); }
        dizer(aviso, msg);
      }
      if (tipo === 'candidatura' && !d.nome) return errado('nome', 'Preencha o seu nome.');
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email || '') && f.querySelector('[name="email"]')) return errado('email', d.email ? 'Confira o e-mail.' : 'Preencha o seu e-mail.');
      if (tipo === 'candidatura' && (d.whatsapp || '').replace(/\D/g, '').length < 11) return errado('whatsapp', 'Confira o WhatsApp com DDD, no formato 011 9.0000.0000.');
      // Escolhas e interesses vão juntos no campo de mensagem
      var linhas = [];
      Object.keys(ROTULOS).forEach(function (k) { if (d[k]) { linhas.push(ROTULOS[k] + ': ' + d[k]); delete d[k]; } });
      if (linhas.length) d.mensagem = linhas.join('\n') + (d.mensagem ? '\n' + d.mensagem : '');
      var b = f.querySelector('button[type=submit]'), rot = b.textContent; b.disabled = true; b.textContent = 'Enviando…'; dizer(aviso, '');
      enviar(d).then(function () {
        if (tipo === 'candidatura') copiarPorEmail(d);
        window.almaConversao && almaConversao(tipo);
        f.reset(); prepararTel(); dizer(aviso, OK[tipo]);
      })
        .catch(function () { dizer(aviso, 'Não foi possível enviar agora. Chame no WhatsApp (11) 99319-6228 ou escreva para contato@almaestudosvisuais.com.br.'); })
        .finally(function () { b.disabled = false; b.textContent = rot; });
    });
  });

  // WhatsApp no formato 0XX 0.0000.0000, com o DDD 011 já preenchido e ajustável
  function formatarTel(v) {
    var n = v.replace(/\D/g, '');
    if (n && n[0] !== '0') n = '0' + n;
    n = n.slice(0, 12);
    var o = n.slice(0, 3);
    if (n.length > 3) o += ' ' + n.slice(3, 4);
    if (n.length > 4) o += '.' + n.slice(4, 8);
    if (n.length > 8) o += '.' + n.slice(8, 12);
    return o;
  }
  function prepararTel() { document.querySelectorAll('input[data-tel]').forEach(function (i) { if (!i.value.replace(/\D/g, '')) i.value = '011 '; }); }
  document.querySelectorAll('input[data-tel]').forEach(function (i) {
    i.addEventListener('input', function () { var fim = i.selectionStart === i.value.length; i.value = formatarTel(i.value); if (fim) i.setSelectionRange(i.value.length, i.value.length); });
  });

  // "Avise-me quando abrir": leva à newsletter com o interesse já marcado
  document.querySelectorAll('[data-interesse]').forEach(function (a) {
    a.addEventListener('click', function () {
      var c = document.querySelector('#novidades input[name="interesse"][value="' + a.dataset.interesse + '"]');
      if (c) c.checked = true;
      setTimeout(function () { var em = document.querySelector('#novidades input[name="email"]'); em && em.focus({ preventScroll: true }); }, 500);
    });
  });
  function dizer(el, t) { if (el) el.textContent = t; }

  // Blog: filtro por tema e busca
  var posts = document.querySelectorAll('.post'), q = document.getElementById('q'), cont = document.querySelector('.contagem'), vazio = document.querySelector('.vazio');
  if (posts.length && cont && vazio) {
    var tag = null;
    function sem(t) { return t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
    var LIM = 12, lim = LIM, mais = document.querySelector('.mais-posts button'), grade = document.querySelector('.posts');
    function filtrar() {
      var termo = sem(q ? q.value.trim() : ''), n = 0, filtrando = tag || termo, vis = 0;
      grade && grade.classList.toggle('filtrando', !!filtrando);
      var ls = document.querySelector('.lidos-sec'); if (ls && ls.dataset.pronta) ls.hidden = !!filtrando;
      posts.forEach(function (p) {
        var ok = (!tag || p.dataset.tag === tag) && (!termo || sem(p.textContent).indexOf(termo) >= 0);
        if (ok) n++;
        var mostra = ok && (filtrando || vis < lim);
        if (mostra) vis++;
        p.hidden = !mostra; if (mostra) p.classList.add('on');
      });
      if (mais) mais.hidden = !!filtrando || n <= lim;
      cont.textContent = filtrando ? n + (n === 1 ? ' texto encontrado' : ' textos encontrados') : cont.dataset.total + (cont.dataset.total === '1' ? ' texto publicado' : ' textos publicados');
      vazio.hidden = n > 0;
    }
    document.querySelectorAll('.tags button').forEach(function (b) {
      b.addEventListener('click', function () {
        var on = b.getAttribute('aria-pressed') !== 'true';
        document.querySelectorAll('.tags button').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', on ? 'true' : 'false'); tag = on ? b.dataset.tag : null; filtrar();
      });
    });
    q && q.addEventListener('input', filtrar);
    mais && mais.addEventListener('click', function () { lim += LIM; filtrar(); });
    filtrar();
  }

  // Blog: "Mais lidos do mês" (pessoas diferentes que abriram cada texto nos últimos 30 dias, pela medição própria).
  // A faixa só aparece com pelo menos quatro textos lidos; antes disso a página abre direto em "Todos os textos".
  var lista = document.querySelector('.lidos'), dados = document.getElementById('blog-dados'), secLidos = document.querySelector('.lidos-sec');
  if (C.medir && C.url && lista && dados && secLidos) {
    var D = JSON.parse(dados.textContent);
    fetch(C.url + '/rest/v1/rpc/mais_vistos', {
      method: 'POST', headers: { apikey: C.key, Authorization: 'Bearer ' + C.key, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_site: 'estudosvisuais', p_dias: 30, p_n: 4 })
    }).then(function (r) { return r.ok ? r.json() : []; }).then(function (r) {
      r = (r || []).filter(function (x) { return D[x.conteudo]; });
      if (r.length < 4) return;
      lista.innerHTML = r.map(function (x) {
        var d = D[x.conteudo];
        return '<li><a class="lido" href="' + x.conteudo + '.html"><div class="foto' + (d.k ? ' ' + d.k : '') + '"><img src="' + d.i + '" alt="" loading="lazy"></div>' +
          '<div class="lido__txt"><span class="cat">' + d.c + '</span><h3 class="t3">' + d.t + '</h3></div></a></li>';
      }).join('');
      var q2 = document.getElementById('q'), on = document.querySelector('.tags [aria-pressed="true"]');
      secLidos.hidden = !!((q2 && q2.value.trim()) || on);
      secLidos.dataset.pronta = '1';
    }).catch(function () {});
  }
})();

// Manifesto (Sobre): os trechos passam para o lado, sem prender a rolagem da página; o botão abre o texto inteiro
(function(){
  var t = document.getElementById('manifesto-texto'), pe = document.querySelector('.manifesto-pe');
  if (!t || !pe) return;
  var ms = [].slice.call(t.querySelectorAll('.momento')), setas = [].slice.call(pe.querySelectorAll('.manifesto-seta'));
  var b = pe.querySelector('.manifesto-abrir'), n = 0, inteiro = false, pedido = 0;
  var suave = matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth';
  function x(k){ return ms[k].offsetLeft - ms[0].offsetLeft; }
  function pintar(){
    pedido = 0;
    if (inteiro) return;
    var p = t.scrollLeft; n = 0;
    ms.forEach(function(m, k){ if (Math.abs(x(k) - p) < Math.abs(x(n) - p)) n = k; });
    ms.forEach(function(m, k){ m.classList.toggle('atual', k === n); });
    setas[0].disabled = n === 0; setas[1].disabled = n === ms.length - 1;
    pe.style.setProperty('--p', (n + 1) / ms.length);
  }
  function ir(k){ t.scrollTo({left: x(Math.max(0, Math.min(ms.length - 1, k))), behavior: suave}); }
  t.classList.add('lado'); pe.hidden = false; pintar();
  t.addEventListener('scroll', function(){ if (!pedido) pedido = requestAnimationFrame(pintar); }, {passive:true});
  t.addEventListener('keydown', function(e){
    if (inteiro || (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft')) return;
    e.preventDefault(); ir(n + (e.key === 'ArrowRight' ? 1 : -1));
  });
  setas.forEach(function(s){ s.addEventListener('click', function(){ ir(n + Number(s.dataset.m)); }); });
  ms.forEach(function(m, k){ m.addEventListener('click', function(){ if (!inteiro && k !== n) ir(k); }); });
  b.addEventListener('click', function(){
    inteiro = !inteiro;
    t.classList.toggle('lado', !inteiro); pe.classList.toggle('inteiro', inteiro);
    b.setAttribute('aria-expanded', inteiro ? 'true' : 'false');
    b.textContent = inteiro ? 'Recolher' : 'Ler o manifesto completo';
    if (!inteiro) { t.scrollLeft = 0; pintar(); document.querySelector('.manifesto-tit').scrollIntoView({block:'center'}); }
  });
})();

// Rodapé: voltar ao topo
document.querySelectorAll('[data-topo]').forEach(function (a) {
  a.addEventListener('click', function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: 'smooth' }); });
});

// Nossas aulas: perguntas frequentes recolhidas, abertas por um botão
(function(){
  var l = document.getElementById('faq-lista'), b = document.querySelector('.faq-abrir');
  if (!l || !b) return;
  l.hidden = true; b.hidden = false;
  b.addEventListener('click', function(){
    var abrir = l.hidden; l.hidden = !abrir;
    b.setAttribute('aria-expanded', abrir ? 'true' : 'false');
    b.textContent = abrir ? 'Ocultar perguntas' : 'Ver perguntas';
    if (abrir) l.querySelectorAll('.rev').forEach(function(e){ e.classList.add('on'); });
  });
})();

// Blog: termos do glossário — toque abre e fecha; no desktop o balão não sai da tela
(function(){
  var termos = document.querySelectorAll('.termo');
  if (!termos.length) return;
  function fechar(exceto){ termos.forEach(function(t){ if (t !== exceto) t.classList.remove('aberto'); }); }
  function ajustar(t){
    t.classList.remove('esq','dir','baixo');
    if (window.innerWidth < 750) return;
    var r = t.getBoundingClientRect(), meio = r.left + r.width / 2;
    var d = t.querySelector('.termo__def'); if (d && r.top - d.offsetHeight < 90) t.classList.add('baixo');
    if (meio < 180) t.classList.add('esq'); else if (window.innerWidth - meio < 180) t.classList.add('dir');
  }
  termos.forEach(function(t){
    t.addEventListener('mouseenter', function(){ ajustar(t); });
    t.addEventListener('focus', function(){ ajustar(t); });
    t.addEventListener('click', function(e){
      if (e.target.closest('.termo__def')) return;
      e.preventDefault(); ajustar(t);
      var abrir = !t.classList.contains('aberto'); fechar(t); t.classList.toggle('aberto', abrir);
      if (!abrir) t.blur();
    });
    t.addEventListener('keydown', function(e){ if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); t.click(); } });
  });
  document.addEventListener('click', function(e){ if (!e.target.closest('.termo')) { fechar(null); var a = document.activeElement; if (a && a.classList && a.classList.contains('termo')) a.blur(); } });
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape') { fechar(null); var a = document.activeElement; if (a && a.classList && a.classList.contains('termo')) a.blur(); } });
})();

// Início: a barra "Agendar aula" do celular aparece quando os botões do topo saem da tela
(function () {
  var barra = document.querySelector('body.inicio .barra-cta'), alvo = document.querySelector('.hero .botoes');
  if (!barra || !alvo) return;
  if (!('IntersectionObserver' in window)) { barra.classList.add('on'); return; }
  new IntersectionObserver(function (es) { barra.classList.toggle('on', !es[0].isIntersecting && es[0].boundingClientRect.top < 0); }).observe(alvo);
})();

// Menu: ao rolar para cima, volta fixo no topo; ao descer, sai de cena
(function () {
  var nav = document.querySelector('header.nav'); if (!nav) return;
  var solida = nav.classList.contains('solida'), h = nav.offsetHeight || 72;
  var ult = Math.max(0, window.scrollY), acum = 0, pedido = false;
  function soltar() { nav.classList.remove('fixa', 'on'); document.body.classList.remove('nav-espaco'); }
  function prender() {
    // entra já escondido, sem animação, para não "piscar" ao passar do topo
    nav.classList.add('sem-anim', 'fixa'); if (solida) document.body.classList.add('nav-espaco');
    nav.offsetHeight; nav.classList.remove('sem-anim');
  }
  function atualizar() {
    pedido = false;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var y = Math.min(Math.max(0, window.scrollY), max); // ignora o "elástico" do iPhone no topo e no fim
    var d = y - ult; ult = y;
    if (document.body.classList.contains('menu-aberto')) return;
    if (y <= 0) { soltar(); acum = 0; return; }
    if (y <= h * 2) { if (!nav.classList.contains('on')) soltar(); return; }
    if (!nav.classList.contains('fixa')) prender();
    // só muda de estado depois de um movimento consistente (evita tremer com rolagens pequenas)
    acum = (d > 0) === (acum > 0) ? acum + d : d;
    if (acum < -24) nav.classList.add('on');
    else if (acum > 24) nav.classList.remove('on');
  }
  window.addEventListener('scroll', function () { if (!pedido) { pedido = true; requestAnimationFrame(atualizar); } }, { passive: true });
})();

// Medição própria do site (Supabase, tabela site_eventos): visualizações, cliques e leituras completas.
// Sem dado pessoal: a sessão é um código aleatório que vale só enquanto a aba estiver aberta.
(function () {
  var C = window.ALMA_CONFIG || {};
  if (!C.medir || !C.url) return;
  function sessao() {
    try { var s = sessionStorage.getItem('alma_s'); if (!s) { s = Math.random().toString(36).slice(2, 12) + Date.now().toString(36); sessionStorage.setItem('alma_s', s); } return s; } catch (e) { return null; }
  }
  var w = window.innerWidth, aparelho = w < 750 ? 'celular' : (w < 990 ? 'tablet' : 'desktop');
  var pagina = location.pathname.replace(/\.html$/, '').replace(/\/index$/, '/') || '/';
  var origem = null; try { if (document.referrer) { var u = new URL(document.referrer); if (u.host !== location.host) origem = u.host.replace(/^www\./, ''); } } catch (e) {}
  var campanha = null; try { campanha = new URLSearchParams(location.search).get('utm_campaign'); } catch (e) {}
  var art = document.querySelector('article[data-leitura]'), conteudo = art ? art.dataset.leitura : null;
  function enviar(ev) {
    ev.site = 'estudosvisuais'; ev.pagina = pagina; ev.sessao = sessao(); ev.aparelho = aparelho; ev.origem = origem; ev.campanha = campanha;
    if (ev.conteudo === undefined) ev.conteudo = conteudo;
    try {
      fetch(C.url + '/rest/v1/rpc/registrar_evento', {
        method: 'POST', keepalive: true,
        headers: { apikey: C.key, Authorization: 'Bearer ' + C.key, 'Content-Type': 'application/json' },
        body: JSON.stringify({ p: ev })
      }).catch(function () {});
    } catch (e) {}
  }
  enviar({ tipo: 'visualizacao' });

  // Leitura completa: a pessoa chegou ao fim do texto (a chamada para a aula, logo depois do último parágrafo)
  if (art && 'IntersectionObserver' in window) {
    var fim = art.querySelector('.artigo-chamada'), feito = false;
    if (fim) {
      var io = new IntersectionObserver(function (es) {
        if (!feito && es.some(function (e) { return e.isIntersecting; })) { feito = true; io.disconnect(); enviar({ tipo: 'leitura' }); }
      });
      io.observe(fim);
    }
  }

  // Cliques em links e botões: onde (seção), o quê (texto do botão) e para onde (endereço)
  function nomeSecao(el) {
    var s = el.closest('section,header,footer,nav,aside,article,form,[id]');
    if (!s) return null;
    if (s.id) return s.id;
    var c = (s.getAttribute('class') || '').split(/\s+/).filter(function (x) { return x && x !== 'wrap' && x !== 'secao' && x !== 'rev' && x !== 'on'; })[0];
    return c || s.tagName.toLowerCase();
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a,button,summary');
    if (!a) return;
    var rot = (a.getAttribute('aria-label') || a.querySelector('h3') && a.querySelector('h3').textContent || a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 120);
    var alvo = a.getAttribute('href') || (a.dataset && a.dataset.tag ? 'tema: ' + a.dataset.tag : (a.type === 'submit' ? 'envio de formulário' : a.tagName.toLowerCase()));
    var dest = null, m = /^([a-z0-9-]+)(\.html)?$/.exec(a.getAttribute('href') || '');
    if (m && (a.classList.contains('post') || a.classList.contains('lido'))) dest = m[1];
    enviar({ tipo: 'clique', rotulo: rot || null, alvo: alvo, secao: nomeSecao(a), conteudo: dest || conteudo });
  }, true);

  // Busca do blog: o termo procurado (depois de uma pausa na digitação), para saber o que as pessoas procuram
  var q = document.getElementById('q'), t = null;
  if (q) q.addEventListener('input', function () {
    clearTimeout(t);
    t = setTimeout(function () { var v = q.value.trim(); if (v.length >= 3) enviar({ tipo: 'clique', secao: 'busca', rotulo: v.slice(0, 60), alvo: 'busca' }); }, 1500);
  });
})();
