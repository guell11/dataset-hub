#!/usr/bin/env python3
"""Gera index.html do hub do dataset a partir da pasta htmls/."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
HTMLS = os.path.join(ROOT, "htmls")

CAT_LABEL = {
    "jogo3d": "Jogos 3D", "motion": "Motion", "three": "Three.js",
    "pagina": "Landing pages", "painel": "Painéis", "historia": "Histórias",
    "jogo": "Jogos 2D", "ascii": "ASCII", "elite": "Motion elite",
    "hiper": "Hiper-realismo", "mapa": "Mapas",
}

items = []
for cat in sorted(os.listdir(HTMLS)):
    cdir = os.path.join(HTMLS, cat)
    if not os.path.isdir(cdir):
        continue
    for fn in sorted(os.listdir(cdir)):
        if not fn.endswith(".html"):
            continue
        path = os.path.join(cdir, fn)
        title = ""
        try:
            with open(path, "rb") as f:
                head = f.read(8192).decode("utf-8", "ignore")
            m = re.search(r"<title[^>]*>(.*?)</title>", head, re.I | re.S)
            if m:
                import html as _hh
                title = _hh.unescape(re.sub(r"\s+", " ", m.group(1)).strip())[:90]
        except OSError:
            pass
        items.append({
            "n": fn[:-5], "c": cat, "t": title or fn[:-5].replace("-", " "),
            "s": os.path.getsize(path), "p": f"htmls/{cat}/{fn}",
        })

cats = {}
for it in items:
    cats[it["c"]] = cats.get(it["c"], 0) + 1
print(f"{len(items)} htmls, categorias: {cats}")

import html as _h
_pop = {}
for _i in items: _pop[_i["c"]] = _pop.get(_i["c"], 0) + 1
items.sort(key=lambda i: (-_pop[i["c"]], i["c"], i["n"]))
_groups = {}
for _i in items: _groups.setdefault(_i["c"], []).append(_i)
_order = sorted(_groups, key=lambda c: -_pop[c])
_mixed, _k = [], 0
while len(_mixed) < len(items):
    for _c in _order:
        if _k < len(_groups[_c]): _mixed.append(_groups[_c][_k])
    _k += 1
items = _mixed
def _size(s):
    return f"{s/1048576:.1f} MB" if s > 1048576 else f"{round(s/1024)} KB"
_chips = ['<button class="chip on">Todos <small>%d</small></button>' % len(items)]
for _c in sorted(_pop, key=lambda c: -_pop[c]):
    _chips.append('<button class="chip">%s <small>%d</small></button>' % (CAT_LABEL.get(_c, _c), _pop[_c]))
_cards = []
for _i in items[:60]:
    _cards.append(
      '<article class="card"><div class="thumb">'
      '<img src="banners/%s.webp" alt="" loading="lazy"><span class="cat">%s</span></div>'
      '<div class="body"><h3>%s</h3><div class="row"><span class="tag">%s</span>'
      '<span class="size">%s · %s</span></div></div></article>'
      % (_i["c"], CAT_LABEL.get(_i["c"], _i["c"]), _h.escape(_i["t"]), CAT_LABEL.get(_i["c"], _i["c"]), _i["n"], _size(_i["s"])))
CHIPS_HTML = "".join(_chips)
CARDS_HTML = "".join(_cards)
COUNT_TXT = f"{len(items):,}".replace(",", ".") + " exemplos"
data = json.dumps(items, ensure_ascii=False, separators=(",", ":"))
labels = json.dumps(CAT_LABEL, ensure_ascii=False)

html = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CodeAtelier pt-BR — Dataset v3 · Hub de exemplos</title>
<meta name="description" content="6.400 exemplos em JSONL para treinar modelos front-end em português: pares de prompt detalhado/simples com think, conversas, matemática, agulha no palheiro e planejamento frontier. Navegue pelos HTMLs gerados.">
<style>
:root{
  --bg:#faf7f1; --bg2:#ffffff; --card:#ffffff; --card2:#f4efe6;
  --ink:#211a33; --muted:#6f6785; --line:#e7dfd2;
  --indigo:#6366f1; --violet:#a855f7; --amber:#f59e0b; --teal:#2dd4bf;
  --r:22px;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:
 linear-gradient(#211a3308 1px,transparent 1px),
 linear-gradient(90deg,#211a3308 1px,transparent 1px),
 radial-gradient(1100px 520px at 85% -10%,#a855f71f,transparent 60%),
 radial-gradient(900px 480px at -10% 0%,#f59e0b26,transparent 55%),var(--bg);
 background-size:44px 44px,44px 44px,auto,auto,auto;
 color:var(--ink);font-family:"Segoe UI",system-ui,-apple-system,Roboto,sans-serif;
 -webkit-font-smoothing:antialiased}
a{color:var(--amber)}
.wrap{max-width:1280px;margin:0 auto;padding:0 22px 90px}
header{padding:56px 0 6px;text-align:left}
.kicker{display:inline-block;background:#fff7e8;border:1px solid var(--line);
 color:var(--amber);border-radius:999px;padding:6px 14px;font-size:13px;
 font-weight:700;letter-spacing:.08em;text-transform:uppercase}
h1{font-size:clamp(38px,6vw,68px);line-height:1.04;margin:20px 0 14px;font-weight:900;
 letter-spacing:-.02em}
h1 .grad{background:linear-gradient(92deg,var(--indigo),var(--violet) 55%,var(--amber));
 -webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:var(--muted);font-size:clamp(16px,2vw,19px);line-height:1.6;max-width:780px}
.stats{display:flex;flex-wrap:wrap;gap:14px;margin:34px 0 8px}
.stat{background:var(--card);border:1px solid var(--line);box-shadow:0 10px 30px #211a3312;
 border-radius:var(--r);padding:18px 22px;min-width:168px;flex:1}
.stat b{display:block;font-size:32px;font-weight:900;letter-spacing:-.01em}
.stat span{color:var(--muted);font-size:14px;line-height:1.45;display:block;margin-top:4px}
.stat:nth-child(1) b{color:var(--amber)} .stat:nth-child(2) b{color:var(--violet)}
.stat:nth-child(3) b{color:#0d9488} .stat:nth-child(4) b{color:#db2777}
section{margin-top:46px}
h2{font-size:28px;font-weight:850;letter-spacing:-.01em;margin-bottom:8px}
.lead{color:var(--muted);line-height:1.65;max-width:820px}
.files{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin-top:22px}
.file{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:20px;box-shadow:0 8px 24px #211a330d}
.file h3{font-size:17px;margin-bottom:6px}
.file p{color:var(--muted);font-size:14px;line-height:1.55}
.file .meta{margin-top:12px;font-size:13px;color:var(--amber);font-weight:700}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:22px}
@media(max-width:760px){.pair{grid-template-columns:1fr}}
.pair .file code{display:block;background:#f7f3ea;border:1px solid var(--line);
 border-radius:14px;padding:12px 14px;margin-top:12px;font-size:13.5px;color:#3d3358;
 white-space:pre-wrap;line-height:1.55}
.toolbar{position:sticky;top:0;z-index:20;background:rgba(250,247,241,.92);
 backdrop-filter:blur(10px);padding:16px 0 12px;margin-top:26px;border-bottom:1px solid var(--line)}
.search{width:100%;background:var(--card);border:1px solid var(--line);color:var(--ink);
 border-radius:999px;padding:14px 22px;font-size:16px;outline:none}
.search:focus{border-color:var(--violet)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.chip{background:var(--card);border:1px solid var(--line);color:var(--muted);
 border-radius:999px;padding:8px 16px;font-size:14px;font-weight:650;cursor:pointer;
 transition:.15s}
.chip:hover{color:var(--ink);border-color:var(--violet)}
.chip.on{background:linear-gradient(92deg,var(--indigo),var(--violet));color:#fff;border-color:transparent}
.chip small{opacity:.75;font-weight:500}
.count{color:var(--muted);font-size:14px;margin:16px 2px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(262px,1fr));gap:18px;margin-top:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);
 overflow:hidden;cursor:pointer;transition:transform .18s,border-color .18s,box-shadow .18s;
 box-shadow:0 8px 24px #211a330d}
.card:hover{transform:translateY(-3px);border-color:var(--violet);box-shadow:0 18px 40px #6d28d926}
.thumb{position:relative;height:158px;background:#f1ebdf;overflow:hidden;border-bottom:1px solid var(--line)}
.thumb img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .35s}
.card:hover .thumb img{transform:scale(1.05)}
.thumb .cat{position:absolute;left:12px;bottom:12px;background:rgba(255,255,255,.92);
 color:#3d2b6e;border-radius:999px;padding:5px 12px;font-size:12.5px;font-weight:800;
 box-shadow:0 4px 14px rgba(33,26,51,.18)}
.thumb .ph{position:absolute;inset:0;display:grid;place-items:center;color:#a79cbd;
 font-size:14px;font-weight:650}
.card .body{padding:14px 18px 16px}
.card h3{font-size:15.5px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;
 -webkit-box-orient:vertical;overflow:hidden;min-height:42px}
.card .row{display:flex;justify-content:space-between;align-items:center;margin-top:10px}
.tag{background:#efe9ff;color:#5b21b6;border-radius:999px;padding:4px 11px;font-size:12.5px;font-weight:700}
.size{color:var(--muted);font-size:12.5px}
.more{display:block;margin:34px auto 0;background:linear-gradient(92deg,var(--indigo),var(--violet));
 color:#fff;border:0;border-radius:999px;padding:15px 38px;font-size:16px;font-weight:750;cursor:pointer}
.more:hover{filter:brightness(1.12)}
.modal{position:fixed;inset:0;background:rgba(33,26,51,.55);z-index:50;display:none;
 align-items:center;justify-content:center;padding:20px}
.modal.open{display:flex}
.sheet{background:var(--bg2);border:1px solid var(--line);border-radius:26px;width:min(1180px,100%);
 height:min(88vh,900px);display:flex;flex-direction:column;overflow:hidden}
.sheet .bar{display:flex;align-items:center;gap:12px;padding:14px 18px;border-bottom:1px solid var(--line)}
.sheet .bar h3{font-size:16px;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.btn{background:var(--card2);border:1px solid var(--line);color:var(--ink);border-radius:999px;
 padding:9px 18px;font-size:14px;font-weight:700;cursor:pointer;text-decoration:none}
.btn:hover{border-color:var(--amber)}
.sheet iframe{flex:1;border:0;background:#fff;width:100%}
footer{margin-top:80px;color:var(--muted);font-size:14px;line-height:1.7;
 border-top:1px solid var(--line);padding-top:26px}
</style>
</head>
<body>
<div class="wrap">
<header>
  <span class="kicker">Dataset · pt-BR · front-end</span>
  <h1>CodeAtelier <span class="grad">Dataset v3</span></h1>
  <p class="sub">6.400 exemplos em JSONL para treinar um modelo que escreve front-end de verdade
  em português — cada código vem em <b>dois prompts</b>: um hiper detalhado com think enxuto e um
  simples, tipo “faz uma landing page bonita”, com think maior planejando cada microdetalhe até o
  resultado final. Todo HTML abaixo foi gerado, renderizado e avaliado antes de entrar.</p>
  <div class="stats">
    <div class="stat"><b>6.400</b><span>linhas JSONL no pacote completo</span></div>
    <div class="stat"><b>3.900</b><span>pares front-end (1.950 códigos × 2 prompts)</span></div>
    <div class="stat"><b>__TOTAL__</b><span>HTMLs navegáveis neste hub</span></div>
    <div class="stat"><b>0</b><span>erros de validação no fechamento</span></div>
  </div>
</header>

<section id="explorar">
  <h2>Explorar os HTMLs</h2>
  <p class="lead">Todos os exemplos front-end do dataset, indexados por categoria.
  Clique num card para abrir e interagir com o HTML de verdade.</p>
  <div class="toolbar">
    <input class="search" id="q" type="search" placeholder="Buscar por nome ou título… (ex.: minecraft, dashboard, chuva)">
    <div class="chips" id="chips">__CHIPS__</div>
  </div>
  <p class="count" id="count">__COUNT__</p>
  <div class="grid" id="grid">__CARDS__</div>
  <button class="more" id="more">Mostrar mais</button>
</section>

<section>
  <h2>O que tem dentro</h2>
  <p class="lead">Cinco arquivos, cada um com uma função no treino. Juntos formam o
  <b>dataset-completo.jsonl</b>.</p>
  <div class="files">
    <div class="file"><h3>Pares front-end</h3>
      <p>Motions, landing pages, painéis, jogos 3D e 2D, Three.js, histórias em cartoon,
      hiper-realismo, ASCII e mapas. Mesmo resultado, dois níveis de prompt.</p>
      <div class="meta">3.900 linhas · dataset-v3-frontend-pares.jsonl</div></div>
    <div class="file"><h3>Conversas com personalidade</h3>
      <p>Diálogos pt-BR com humor, sarcasmo inteligente e técnica de placas — para o modelo
      conversar como gente, não como manual.</p>
      <div class="meta">1.000 linhas · dataset2-conversas-1000.jsonl</div></div>
    <div class="file"><h3>Agulha no palheiro</h3>
      <p>Contexto longo com um fato escondido no meio do ruído. Treina leitura atenta e
      memória de contexto antigo.</p>
      <div class="meta">500 linhas · contexto-longo-agulha-500.jsonl</div></div>
    <div class="file"><h3>Planejamento frontier</h3>
      <p>Decomposição de tarefas, estado de trabalho vivo, invariantes e autocorreção no
      meio do caminho — o jeito que os modelos de fronteira pensam.</p>
      <div class="meta">600 linhas · planejamento-frontier-600.jsonl</div></div>
    <div class="file"><h3>Matemática complexa</h3>
      <p>Álgebra, cálculo, probabilidade, combinatória e otimização com think longo e conta
      conferida por avaliador separado.</p>
      <div class="meta">400 linhas · matematica-complexa-400.jsonl</div></div>
    <div class="file"><h3>Régua de qualidade</h3>
      <p>Exemplo mediano contamina o modelo final. Cada HTML foi renderizado em tela larga e
      estreita, sem sobreposição, sem CDN, com SVG à altura do design — e reprovado sem dó
      quando não atingia a régua.</p>
      <div class="meta">render provado · avaliador separado</div></div>
  </div>
</section>

<section>
  <h2>Um código, dois prompts</h2>
  <p class="lead">A ideia central do dataset: o modelo aprende a executar especificação detalhada
  <i>e</i> a planejar sozinho a partir de um pedido simples — chegando ao mesmo resultado.</p>
  <div class="pair">
    <div class="file"><h3>Prompt hiper detalhado → think reduzido</h3>
      <p>O usuário define tudo; o think só executa com precisão.</p>
      <code>“Landing page para uma cafeteria artesanal, hero com
foto à direita, paleta creme e marrom, tipografia
serifada nos títulos, seção de cardápio em grid de
3 colunas, botão de reserva fixo no mobile…”</code></div>
    <div class="file"><h3>Prompt simples → think maior</h3>
      <p>O usuário pede pouco; o think planeja cada microdetalhe.</p>
      <code>“faz uma landing page bonita pra uma cafeteria”

→ objetivo, restrições, paleta, hierarquia, seções,
  microinterações, responsivo, verificação final…</code></div>
  </div>
</section>

<footer>
  CodeAtelier pt-BR · Dataset v3 — feito à mão, exemplo por exemplo, com render provado.<br>
  Estrutura do repositório: <code>index.html</code> (este hub) · <code>htmls/</code> por categoria ·
  <code>jsonl/</code> com os cinco arquivos e o completo.
</footer>
</div>

<div class="modal" id="modal" role="dialog" aria-modal="true">
  <div class="sheet">
    <div class="bar">
      <h3 id="mtitle"></h3>
      <a class="btn" id="mopen" target="_blank" rel="noopener">Abrir em nova aba</a>
      <button class="btn" id="mclose">Fechar ✕</button>
    </div>
    <iframe id="mframe" title="Pré-visualização do exemplo"></iframe>
  </div>
</div>

<script>
const ITEMS = __DATA__;
const LABELS = __LABELS__;
const PAGE = 60;
let cat = "todos", query = "", shown = PAGE;

const grid = document.getElementById("grid");
const count = document.getElementById("count");
const moreBtn = document.getElementById("more");
const chipsEl = document.getElementById("chips");

const counts = {};
ITEMS.forEach(i => counts[i.c] = (counts[i.c] || 0) + 1);
const order = Object.keys(counts).sort((a, b) => counts[b] - counts[a]);

function chip(id, label, n) {
  const b = document.createElement("button");
  b.className = "chip" + (cat === id ? " on" : "");
  b.innerHTML = label + " <small>" + n + "</small>";
  b.onclick = () => { cat = id; shown = PAGE; render(); };
  return b;
}
function renderChips() {
  chipsEl.innerHTML = "";
  chipsEl.appendChild(chip("todos", "Todos", ITEMS.length));
  order.forEach(c => chipsEl.appendChild(chip(c, LABELS[c] || c, counts[c])));
}
function filtered() {
  const q = query.trim().toLowerCase();
  return ITEMS.filter(i =>
    (cat === "todos" || i.c === cat) &&
    (!q || i.n.toLowerCase().includes(q) || i.t.toLowerCase().includes(q)));
}
function fmtSize(s) {
  return s > 1048576 ? (s / 1048576).toFixed(1) + " MB" : Math.round(s / 1024) + " KB";
}
function render() {
  renderChips();
  const list = filtered();
  count.textContent = list.length.toLocaleString("pt-BR") + " exemplos" +
    (cat !== "todos" ? " em " + (LABELS[cat] || cat) : "") +
    (query ? " para “" + query + "”" : "");
  grid.innerHTML = "";
  list.slice(0, shown).forEach(i => {
    const card = document.createElement("article");
    card.className = "card";
    card.innerHTML =
      '<div class="thumb"><img src="banners/' + i.c + '.webp" alt="" loading="lazy">' +
      '<span class="cat">' + (LABELS[i.c] || i.c) + '</span></div>' +
      '<div class="body"><h3></h3><div class="row">' +
      '<span class="tag">' + (LABELS[i.c] || i.c) + '</span>' +
      '<span class="size">' + i.n + " · " + fmtSize(i.s) + "</span></div></div>";
    card.querySelector("h3").textContent = i.t;
    card.onclick = () => openModal(i);
    grid.appendChild(card);
  });
  moreBtn.style.display = list.length > shown ? "block" : "none";
  moreBtn.textContent = "Mostrar mais (" +
    Math.min(PAGE, list.length - shown) + " de " +
    (list.length - shown).toLocaleString("pt-BR") + " restantes)";
}
moreBtn.onclick = () => { shown += PAGE; render(); };
document.getElementById("q").addEventListener("input", e => {
  query = e.target.value; shown = PAGE; render();
});

const modal = document.getElementById("modal");
function openModal(i) {
  document.getElementById("mtitle").textContent = i.t + "  ·  " + i.p;
  document.getElementById("mframe").src = i.p;
  document.getElementById("mopen").href = i.p;
  modal.classList.add("open");
  document.body.style.overflow = "hidden";
}
function closeModal() {
  modal.classList.remove("open");
  document.getElementById("mframe").src = "about:blank";
  document.body.style.overflow = "";
}
document.getElementById("mclose").onclick = closeModal;
modal.addEventListener("click", e => { if (e.target === modal) closeModal(); });
addEventListener("keydown", e => { if (e.key === "Escape") closeModal(); });

render();
</script>
</body>
</html>
"""

out = (html.replace("__CHIPS__", CHIPS_HTML).replace("__CARDS__", CARDS_HTML)
           .replace("__COUNT__", COUNT_TXT).replace("__DATA__", data)
           .replace("__LABELS__", labels)
           .replace("__TOTAL__", f"{len(items):,}".replace(",", ".")))
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(out)
print("index.html:", len(out), "bytes")
