"""Vídeo no formato "música": fundo de clipes de paisagem + palavra cantada grande no centro (sem frase embaixo).

Uso: python3 producao/scripts/gerar_musica.py musicas/NNN-nome.json
O JSON tem: {"musica": "caminho.mp3", "referencia": "João 15:13", "buscas": ["sunset silhouette", ...],
             "legenda": "texto do post", "hashtags": [...]}
Saída: videos/NNN-nome.mp4 (+ .jpg, .txt, .json), igual aos outros vídeos.
Requer: PIXABAY_KEY no ambiente, faster-whisper, playwright, ffmpeg.
"""
import json, os, re, subprocess, sys, tempfile, urllib.parse, urllib.request
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
W, H, FPS = 1080, 1920, 30
CENA = 5.5          # segundos por clipe de fundo
CACHE = os.path.join(RAIZ, "producao", "cache_clipes")
# O TikTok estava rotulando como IA: o Pixabay tem clipes gerados por IA (ex.: 253345, "ai generated").
# Usamos só vídeos antigos (id <= ID_MAX ≈ fim de 2023, antes dos geradores de vídeo) e recusamos etiquetas suspeitas.
ID_MAX = 185000
FILTRO_COR = True   # só cenas quentes (laranja/vermelho) ou noturnas escuras
# visual estilo "trap gospel" (referência do dono): céu laranja/vermelho saturado, sombras frias, contraste alto
GRADE = ("eq=contrast=1.15:saturation=1.85:brightness=0.02:gamma=1.05,"   # bem saturado (pedido do dono, 18/11)
         "colorbalance=rs=-.05:bs=.07:rm=.08:bm=-.06:rh=.12:gh=.04:bh=-.10,vignette=PI/5")
# drone 4K (formato novo): saturado, mas sem estourar o sol e um pouco mais escuro para o texto
GRADE_4K = ("eq=contrast=1.08:saturation=1.5:brightness=-0.04,"
            "colorbalance=rs=-.04:bs=.05:rm=.06:bm=-.05:rh=.08:gh=.03:bh=-.08,vignette=PI/4")
# clipes já vistos e reprovados (IA, 3D, desenho, fora do tema): nunca usar
# palavras proibidas inteiras (como substring dariam falso positivo: "bar" em "barn", "gin" em "imagine")
PROIBIDAS_PALAVRA = {"bar", "pub", "club", "party", "toast", "cheers", "rum", "gin", "pint", "joint", "lighter", "beverage", "booze"}
VETADOS = {"149924", "119283", "49377", "144403", "90998", "158353", "65956", "136836", "199", "3614", "150604", "74387", "cv-beNVCuVBCn", "cv-bJ7KveC5oR", "cv-79JVmW8DHo", "cv-agYtmAUZkh", "cv-HD3Tqf2ndH", "cv-XqrXhQBw8W", "cv-GkauTGtpFC", "416", "148047", "149477", "88223", "20865", "149478", "175152", "141046", "87561", "51919", "142754", "36722", "35009", "cv-koWxwjWjgq", "cv-IqGh8ykjkA", "cv-ArZqQPzqci", "cv-BuE1Agw1dr", "cv-mMDgwJK90e", "143428", "12697", "112365", "117048", "3625", "28098", "11832", "168213", "155672", "31313", "cv-jcnqRhSiGS", "86242", "cv-SBDKigfwFP", "cv-inqghNWZPc", "cv-lfMBQp6B7G", "cv-SkSvkteeDr", "cv-bysa5ubh6S", "cv-saDe0TN6BS", "45057", "138667", "77004", "144673", "43851", "934", "39156", "136502", "143615", "43865", "105438", "105437", "91678", "151774", "107272", "9374", "4852", "11620", "5479", "167216", "132933", "67197", "9373", "161887", "12609", "11610", "142271", "100595", "87252", "7826", "9375", "701", "130624", "14721", "161885", "122360", "60", "2295", "30643", "32936", "80860", "92725", "42047", "39972", "5647", "65101", "130331", "130330", "65390", "20269", "172668", "7418", "43631", "164360", "12126", "4385", "2351", "75047", "148212", "148196", "81872", "148197", "77916", "78888", "9831", "2293", "4737", "7376", "3616", "27111", "10809", "177223", "2347", "1694", "107581", "135138", "148538", "35693", "176207", "76888", "26771", "22070", "76124", "151053", "3171", "20466", "20467", "2678", "21782", "1405", "2689", "55002", "8389", "148525", "10685", "22761", "8812", "15401", "925", "24333", "16111", "84973", "116828", "140029", "21943", "140803", "50294", "11283", "14869", "181314", "19706", "47551", "85338", "130513", "24105", "26793", "1844", "24603", "22544", "135320", "9151", "9153", "23258", "5278", "136458", "57470", "179333", "76621", "39183", "152798", "2266", "1700", "132846", "156466", "15909", "","107558", "144761", "3627", "380", "846", "23678", "46637", "180667", "140230", "184538", "47407", "170300", "305", "153221", "253345", "49038", "34091", "3608", "138370", "153296", "101795", "23162", "38084"}
PROIBIDAS = ["ai generated", "ai-generated", "generative", "artificial intelligence", "midjourney", "stable diffusion",
             "render", "3d", "animation", "animated", "cgi", "illustration", "cartoon", "digital art",
             "cigarette", "smok", "phone", "smartphone", "mobile", "helicopter", "airplane", "military", "yoga", "meditat", "zen", "buddha", "bikini", "swimsuit", "underwater", "sexy", "lingerie", "beach girl", "tobacco", "alcohol", "beer", "wine", "whisky", "drunk", "cigar", "vape", "vaping", "hookah", "shisha", "joint", "marijuana", "cannabis", "ashtray", "lighter", "nightclub", "kangaroo", "selfie", "zoo", "lemur", "primate", "monkey", "dog", "puppy", "tornado", "hurricane", "disaster", "fantasy", "mushroom", "toy", "sheep", "lamb", "green screen", "chroma", "dice", "holi", "chess", "trophy", "good morning", "macaron", "crocodile", "alligator", "reptile", "galaxy", "fantasy art", "digital painting", "vector", "astronaut", "space suit", "mars", "neon sign", "lettering", "video game", "gaming", "console", "controller", "keyboard", "ambulance", "bumper", "amusement park", "hindu", "aarti", "temple ritual", "ganges", "sticker", "emoji", "kawaii", "pot", "cooking pot", "stove", "board game", "playing cards", "tarot", "laptop", "teddy", "plush", "heart", "valentine", "ball pit", "flag", "fantasy", "shirtless", "treadmill", "kiss", "kissing", "donut", "dessert", "abstract", "bra", "underwear", "cleavage", "crop top", "shirtless", "topless", "swimwear", "beachwear", "lingerie", "silhouette dance", "alpha", "transparent", "matte", "animal", "wildlife", "goat", "marmot", "mammal", "rodent", "bird", "pet", "cards", "poker", "casino", "gambling", "oscar", "award", "cinema", "projector", "meat", "steak", "muslim", "islam", "mosque", "pregnant", "powder", "leopard", "fish dish", "food plate", "skateboard", "squirrel", "duck", "swan", "bungee", "windmill", "turbine", "turntable", "vinyl", "bokeh", "ruins", "abandoned", "children illustration", "kids cartoon", "cat", "kitten", "pelican", "portrait", "character", "avatar", "model 3d", "virtual", "insect", "mantis", "bug", "scared", "fear", "horror", "chicken", "hen", "rooster", "farm animal", "cattle", "cow", "pig", "neon", "shopping", "market", "hospital", "medical", "abstract", "technology", "digital", "cyber", "futuristic", "particles", "cocktail", "vodka", "liquor", "champagne", "whiskey", "tequila", "brewery", "drug", "weapon", "gun"]


def sh(*a, **k):
    return subprocess.run(list(a), check=True, **k)


# ---------- 1. letra com o tempo de cada palavra ----------
def palavras(mp3, dica=""):
    from faster_whisper import WhisperModel
    raw = sh("ffmpeg", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "f32le", "-", capture_output=True).stdout
    audio = np.frombuffer(raw, np.float32)
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, language="pt", word_timestamps=True, initial_prompt=dica or None)
    return [(w.start, w.end, w.word.strip()) for s in segs for w in s.words if w.word.strip()]


def frases(ws):
    """agrupa palavras em frases (quebra em pontuação ou pausa > 0,8 s)"""
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(w)
        fim = re.search(r"[.,!?;:]$", w[2]) or (i + 1 < len(ws) and ws[i + 1][0] - w[1] > 0.8) or i + 1 == len(ws)
        if fim: out.append(cur); cur = []
    return out


# ---------- 2. clipes de fundo (Pixabay: uso comercial liberado, sem crédito obrigatório) ----------
def coverr(q, cena, evitar=()):
    """busca no Coverr e devolve no mesmo formato dos hits do Pixabay (id 'cv-...')"""
    url = "https://api.coverr.co/videos?" + urllib.parse.urlencode({"query": q, "page_size": 40, "urls": "true"})
    try:
        hits = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": "Bearer proxy-injected",
                                                                                     "User-Agent": "Mozilla/5.0"}), timeout=30)).get("hits", [])
    except Exception:
        return []
    palavras = {w for w in re.findall(r"[a-z]+", q.lower()) if len(w) > 2}
    out = []
    for h in hits:
        texto = (h.get("title", "") + " " + " ".join(h.get("tags") or []) + " " + (h.get("description") or "")).lower()
        if h.get("is_ai_generated") or float(h.get("duration") or 0) < cena + 1: continue
        acertos = palavras & set(re.findall(r"[a-z]+", texto))
        if len(acertos) < min(2, len(palavras)): continue                       # o clipe tem que ter a ver com a busca (2 palavras)
        if any(t in texto for t in list(PROIBIDAS) + [e for e in evitar if not str(e).isdigit()]): continue
        if set(re.findall(r"[a-z]+", texto)) & PROIBIDAS_PALAVRA: continue
        cid = "cv-" + h["id"]
        if cid in VETADOS or cid in [str(e) for e in evitar]: continue
        u = (h.get("urls") or {}).get("mp4_download") or (h.get("urls") or {}).get("mp4")
        if u: out.append({"id": cid, "url_direta": u, "duration": h.get("duration"), "tags": texto})
    return out


def clipes(buscas, n, cena=CENA, evitar=(), ja_usados=frozenset()):
    """n clipes reais e diferentes, alternando as buscas (1º resultado de cada, depois o 2º de cada...)."""
    os.makedirs(CACHE, exist_ok=True)
    chave = os.environ["PIXABAY_KEY"]; listas = []
    for q in buscas:
        hits = []
        for pg in (1, 2):   # 2 páginas: mais opções inéditas
            url = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode({"key": chave, "q": q, "per_page": 80, "page": pg, "safesearch": "true"})
            try: hits += json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))["hits"]
            except Exception: break
        ok = [h for h in hits if h["duration"] >= cena + 1 and h["id"] <= ID_MAX            # só filmagens reais (até o fim de 2023)
              and str(h["id"]) not in VETADOS and str(h["id"]) not in [str(e) for e in evitar]  # ids vetados à mão
              and not any(t in h["tags"].lower() for t in list(PROIBIDAS) + [e for e in evitar if not str(e).isdigit()])
              and not (set(re.findall(r"[a-z]+", h["tags"].lower())) & PROIBIDAS_PALAVRA)]  # IA, animação, impróprios, + "evitar" do vídeo
        listas.append((q, ok))
    # Coverr (banco principal desde 16/11): filmagens reais curadas; Pixabay vira reserva no fim de cada lista
    listas = [(q, coverr(q, cena, evitar) + ok) for q, ok in listas]
    def baixa(vid, url):
        f = os.path.join(CACHE, f"{vid}.mp4")
        if not os.path.exists(f):
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})  # o CDN recusa pedidos sem User-Agent
            open(f, "wb").write(urllib.request.urlopen(req, timeout=120).read())
        return f
    def no_estilo(f):
        """recusa cenas claras e azuladas (céu azul de dia, lago, branco): o estilo é laranja/vermelho ou noite escura"""
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", "1.5", "-i", f, "-frames:v", "1", "-vf", "scale=64:64",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(raw) < 64 * 64 * 3: return False
        px = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(float); r, g, b = px.mean(0); lum = px.mean()
        return lum < 55 or r > b + 8
    # 1ª passada: só clipes que nunca apareceram em outro vídeo; 2ª passada (se faltar): libera os já usados
    def vazio(f):
        """recusa cena quase lisa (preto, branco, cinza): não prende a atenção"""
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", "2", "-i", f, "-frames:v", "1", "-vf", "scale=64:64,format=gray",
                              "-f", "rawvideo", "-"], capture_output=True).stdout
        if len(raw) < 64 * 64: return True
        px = np.frombuffer(raw, np.uint8).astype(float)
        return px.std() < 22 or px.mean() < 18
    arquivos, vistos = [], set()
    for permite_usados in (False, True):
        rodada = 0
        while len(arquivos) < n and any(len(ok) > rodada for _, ok in listas):
            for q, ok in listas:
                if len(arquivos) >= n: break
                if len(ok) > rodada and ok[rodada]["id"] not in vistos:
                    h = ok[rodada]
                    if not permite_usados and str(h["id"]) in ja_usados: continue
                    vistos.add(h["id"])
                    try: f = baixa(h["id"], h.get("url_direta") or (h["videos"].get("medium") or h["videos"]["large"])["url"])
                    except Exception: continue
                    if FILTRO_COR and not no_estilo(f): continue
                    if vazio(f): continue
                    arquivos.append((h["id"], f, q))
            rodada += 1
    return arquivos


def compasso(audio_path):
    """duração de 1 compasso (4 batidas), medida pelos graves da música"""
    raw = sh("ffmpeg", "-loglevel", "error", "-i", audio_path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-", capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); hop = 160
    fr = np.array([np.abs(np.fft.rfft(x[i * hop:i * hop + 1024] * np.hanning(1024))) for i in range(len(x) // hop - 7)])
    f = np.fft.rfftfreq(1024, 1 / 16000)
    graves = fr[:, (f > 30) & (f < 150)].sum(1); fluxo = np.maximum(np.diff(graves), 0); fluxo -= fluxo.mean()
    ac = np.correlate(fluxo, fluxo, "full")[len(fluxo) - 1:]; lags = np.arange(len(ac)) * hop / 16000
    m = (lags > 0.45) & (lags < 1.0)   # batida entre 60 e 133 BPM (trap em half-time cai aqui)
    batida = lags[m][np.argmax(ac[m])]
    return 4 * batida


# ---------- 3. camadas de texto (PNG transparentes desenhados no navegador) ----------
PAGINA = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face { font-family: F; font-weight: 600; src: url("file://%(fontes)s/fraunces-latin-600.woff2"); }
@font-face { font-family: F; font-weight: 600; src: url("file://%(fontes)s/fraunces-latin-ext-600.woff2"); unicode-range: U+0100-024F; }
@font-face { font-family: F; font-weight: 500; src: url("file://%(fontes)s/fraunces-latin-500.woff2"); }
@font-face { font-family: F; font-weight: 500; src: url("file://%(fontes)s/fraunces-latin-ext-500.woff2"); unicode-range: U+0100-024F; }
@font-face { font-family: M; font-weight: 100 900; src: url("file://%(fontes)s/montserrat-latin.woff2"); }
@font-face { font-family: M; font-weight: 100 900; src: url("file://%(fontes)s/montserrat-latin-ext.woff2"); unicode-range: U+0100-024F; }
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:F,serif;color:#fff}
#grande{position:absolute;left:60px;right:60px;top:780px;height:200px;display:flex;align-items:center;justify-content:center;
  font-weight:600;letter-spacing:.24em;text-transform:uppercase;white-space:nowrap;
  text-shadow:0 0 30px rgba(255,236,200,.55),0 4px 18px rgba(0,0,0,.45)}
#versos{font-family:M,sans-serif;position:absolute;left:0;right:0;top:700px;height:520px;padding:0 180px 0 70px;box-sizing:border-box;
  background:radial-gradient(ellipse 75%% 42%% at 50%% 50%%, rgba(0,0,0,.55), rgba(0,0,0,0) 85%%);display:none;align-items:center;justify-content:center;text-align:center;
  font-weight:600;line-height:1.3;white-space:pre-line;text-wrap:balance;letter-spacing:0;
  text-shadow:0 2px 6px rgba(0,0,0,.9),0 0 28px rgba(0,0,0,.6)}
#marca{position:absolute;left:0;right:0;top:1000px;text-align:center;opacity:.85}
#marca svg{display:block;margin:0 auto 8px}
#marca div{font-size:22px;font-weight:500;letter-spacing:.3em;text-transform:uppercase;text-shadow:0 2px 8px rgba(0,0,0,.5)}
</style></head><body>
<div id="grande"><span id="g"></span></div>
<div id="versos"></div>
<div id="marca"><svg width="46" height="70" viewBox="0 0 46 70"><defs><linearGradient id="ouro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe7a3"/><stop offset="1" stop-color="#c8902c"/></linearGradient></defs><g fill="url(#ouro)" style="filter:drop-shadow(0 0 8px rgba(255,200,90,.8))"><rect x="19" y="0" width="8" height="70" rx="2"/><rect x="0" y="18" width="46" height="8" rx="2"/></g></svg>
<div>Ainda de Pé</div></div>
<script>
const ESCALA = 0.76, TAM_CAPA = 104;   // texto ~25%% menor (pedido do dono, 16/11)
window.desenhar = async (c) => {
  await document.fonts.ready;
  const g = document.getElementById("g"); g.textContent = c.grande || "";
  const box = document.getElementById("grande"), marca = document.getElementById("marca"), vs = document.getElementById("versos");
  vs.style.display = "none"; box.style.display = "flex"; marca.style.display = c.sem_marca ? "none" : "block";
  if (c.versos !== undefined) {   // modo minimalista: 2 versos por vez, sem palavra grande
    box.style.display = "none"; vs.style.display = c.versos ? "flex" : "none";
    vs.innerHTML = ""; const linhas = (c.versos || "").split(String.fromCharCode(10)).map(t => { const d = document.createElement("div"); d.textContent = t; d.style.whiteSpace = "nowrap"; d.style.display = "inline-block"; vs.appendChild(d); return d; });
    vs.style.flexDirection = "column";
    await document.fonts.load('600 60px M', c.versos || 'a');   // Montserrat carregada antes de medir
    let tam = c.capa ? 80 : 68; vs.style.fontSize = tam + "px";   // letra maior (pedido do dono, 7/12)   // cada verso numa linha só
    // área segura do TikTok (24/11): à direita ficam os botões (perfil, curtir) -> texto até x=900
    while (linhas.some(d => d.offsetWidth > 830) && tam > 48) { tam -= 2; vs.style.fontSize = tam + "px"; }
    linhas.forEach(d => { if (d.offsetWidth > 830) { d.style.whiteSpace = "normal"; d.style.display = "block"; d.style.maxWidth = "830px"; } });   // só quebra o verso que não cabe
    vs.style.opacity = c.entrada ? .4 : 1; vs.style.filter = c.entrada ? "blur(3px)" : "none";
    marca.style.display = "block"; marca.style.top = "270px"; return;   // abaixo da barra de busca do TikTok (24/11)   // logo + "Ainda de Pé" sempre no alto (pedido do dono, 23/11)
  }
  if (c.capa) {   // capa: frase-gancho inteira (é o 1º quadro, que o TikTok usa de thumbnail)
    box.style.top = "560px"; box.style.height = "520px"; marca.style.top = "1110px";
    box.style.background = "radial-gradient(ellipse 60%% 55%% at 50%% 50%%, rgba(0,0,0,.72), rgba(0,0,0,0) 80%%)";
    g.style.whiteSpace = "normal"; g.style.maxWidth = "940px"; g.style.lineHeight = "1.12"; g.style.textAlign = "center";
    let tam = TAM_CAPA; g.style.fontSize = tam + "px";
    while ((g.offsetHeight > 500 || g.offsetWidth > 960) && tam > 50) { tam -= 4; g.style.fontSize = tam + "px"; }
  } else {
    box.style.top = "780px"; box.style.height = "200px"; marca.style.top = "1000px"; box.style.background = "none";
    g.style.whiteSpace = "nowrap"; g.style.maxWidth = "none"; g.style.lineHeight = "normal";
    let tam = Math.round((c.tam || 150) * ESCALA); g.style.fontSize = tam + "px";
    while (g.offsetWidth > 960 && tam > 40) { tam -= 4; g.style.fontSize = tam + "px"; }
  }
  g.style.filter = c.entrada ? "blur(6px)" : "none";
  g.style.opacity = c.entrada ? .55 : 1;
  g.style.display = "inline-block";
  g.style.transform = c.entrada ? "scale(1.18)" : "none";
};
</script></body></html>"""


def camada_texto(estados, pasta):
    """estados = [(duração, {grande, frase, entrada}), ...] -> vídeo .mov com transparência"""
    pag = os.path.join(pasta, "texto.html")
    open(pag, "w", encoding="utf-8").write(PAGINA % {"fontes": os.path.join(RAIZ, "producao", "fontes")})
    js = os.path.join(pasta, "estados.json")
    json.dump([e for _, e in estados], open(js, "w", encoding="utf-8"), ensure_ascii=False)
    script = os.path.join(pasta, "render_texto.js")
    open(script, "w").write("""
const { chromium } = require("playwright"); const fs = require("fs");
(async () => { const [pag, js, out] = process.argv.slice(2); const est = JSON.parse(fs.readFileSync(js, "utf8"));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto("file://" + pag);
  for (let i = 0; i < est.length; i++) { await p.evaluate(c => window.desenhar(c), est[i]);
    await p.screenshot({ path: `${out}/t${String(i).padStart(4, "0")}.png`, omitBackground: true }); }
  await b.close(); })();""")
    sh("node", script, pag, js, pasta)
    lista = os.path.join(pasta, "texto.txt")
    with open(lista, "w") as f:
        for i, (dur, _) in enumerate(estados):
            f.write(f"file 't{i:04d}.png'\nduration {max(dur, 1 / FPS):.3f}\n")
        f.write(f"file 't{len(estados) - 1:04d}.png'\n")
    mov = os.path.join(pasta, "texto.mov")
    sh("ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-r", str(FPS),
       "-c:v", "qtrle", "-pix_fmt", "argb", mov)
    return mov


def gerar(cfg_path):
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    nome = os.path.splitext(os.path.basename(cfg_path))[0]
    mp3 = os.path.join(RAIZ, cfg["musica"]) if not os.path.isabs(cfg["musica"]) else cfg["musica"]
    tmp = tempfile.mkdtemp(prefix="musica-")
    if cfg.get("trechos"):  # junta partes da música, ex.: [[0, 53.5], [134, 158]], com transição de 2 s
        ins, filt = [], []
        for i, (a, b) in enumerate(cfg["trechos"]):
            ins += ["-ss", str(a), "-to", str(b), "-i", mp3]
        cad = "[0:a]"
        for i in range(1, len(cfg["trechos"])):
            filt.append(f"{cad}[{i}:a]acrossfade=d=2:c1=tri:c2=tri[x{i}]"); cad = f"[x{i}]"
        cortada = os.path.join(tmp, "musica.wav")
        if filt: sh("ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(filt), "-map", cad, cortada)
        else: sh("ffmpeg", "-y", "-loglevel", "error", *ins, "-af", "afade=t=in:d=0.15", cortada)  # um trecho só
        mp3 = cortada
    dur = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3, capture_output=True, text=True).stdout)
    ref = cfg["referencia"]

    ws = palavras(mp3, cfg.get("letra", ""))
    # correções do reconhecimento (ex.: {"esfalto": "asfalto"}); mantém a pontuação original
    cor = {k.lower(): v for k, v in cfg.get("correcoes", {}).items()}
    def corrige(t):
        m = re.match(r"^(.*?)([.,;:!?…]*)$", t); base, pont = m.group(1), m.group(2)
        return cor.get(base.lower(), base) + pont
    ws = [(a, b, corrige(t)) for a, b, t in ws]
    # trechos que o reconhecimento errou: [[início, fim, "texto certo"], ...] (palavras distribuídas por igual)
    if cfg.get("so_letra"): ws = []   # letra inteira vem de "substituir" (tempos das frases); ignora o reconhecimento
    for ini, fim, txt in cfg.get("substituir", []):
        if isinstance(txt, list):  # tempos marcados à mão: [[t, "texto"], ...]
            novas = [(t, (txt[i + 1][0] if i + 1 < len(txt) else fim) - 0.05, p) for i, (t, p) in enumerate(txt)]
        else:
            ps = txt.split(); passo = (fim - ini) / max(len(ps), 1)  # texto vazio = só apaga o trecho
            novas = [(ini + i * passo, ini + (i + 1) * passo - 0.05, p) for i, p in enumerate(ps)]
        ws = sorted([w for w in ws if not (ini <= w[0] < fim)] + novas, key=lambda w: w[0])
    json.dump(ws, open(os.path.join(tmp, "palavras.json"), "w"), ensure_ascii=False)
    fr = frases(ws)
    frase_de = {}
    for k, f in enumerate(fr):
        for w in f: frase_de[w] = re.sub(r"[.,;:!?]+$", "", " ".join(x[2] for x in f))

    # estados do texto ao longo do tempo
    # capa = 1ª frase cantada (ou "capa" da config), inteira e nítida desde o 1º quadro
    capa_txt, k_fim = cfg.get("capa"), 0
    if fr:
        k_fim = len(fr[0])
        if len(fr[0]) < 4 and len(fr) > 1: k_fim += len(fr[1])   # frase curta demais: junta a próxima
        if not capa_txt: capa_txt = re.sub(r"[.;:!?…]+$", "", " ".join(x[2] for x in ws[:k_fim]))
        else: k_fim = min(len(capa_txt.split()), len(ws))   # capa escolhida: pula as palavras que ela já mostra
    fim_capa = max(ws[k_fim - 1][1] + 0.15, 1.5) if fr else 1.5
    eventos = [(0.0, {"grande": capa_txt or ref, "capa": True, "frase": ""})]
    for i, w in enumerate(ws):
        if i < k_fim: continue   # já está na capa
        a, b, txt = w
        prox = ws[i + 1][0] if i + 1 < len(ws) else dur
        palavra = re.sub(r"[.,;:!?…\"“”]+", "", txt)
        a = max(a, fim_capa)
        if a >= prox: continue
        eventos.append((a, {"grande": palavra, "frase": frase_de[w], "entrada": True}))
        eventos.append((min(a + 0.09, prox), {"grande": palavra, "frase": frase_de[w]}))
        if prox - b > 1.2:  # pausa longa: volta para a referência
            eventos.append((b + 0.4, {"grande": "", "frase": "", "sem_marca": True}))   # sem voz: tela limpa (pedido do dono, 23/11)
    if cfg.get("versos"):   # [[início, fim, "verso 1\nverso 2"], ...] (tempos do áudio já cortado)
        eventos = []
        for i, (a, b, txt) in enumerate(cfg["versos"]):
            prox = cfg["versos"][i + 1][0] if i + 1 < len(cfg["versos"]) else dur
            ext = {"capa": True} if i == 0 else {"sem_marca": True}
            if i: eventos.append((a, {"versos": txt, "entrada": True, **ext}))
            eventos.append((0.0 if i == 0 else a + 0.12, {"versos": txt, **ext}))
            if prox - b > 1.0: eventos.append((b + 0.6, {"versos": "", "sem_marca": True}))
    eventos.sort(key=lambda e: e[0])
    estados = [((eventos[i + 1][0] if i + 1 < len(eventos) else dur) - t, e) for i, (t, e) in enumerate(eventos)]
    estados = [(d, e) for d, e in estados if d > 0.001]
    mov = camada_texto(estados, tmp)

    # fundo: clipes de 5,5 s, recortados para 9:16, leve zoom, tom quente e escurecido para o texto
    # troca de clipe no ritmo: 1 compasso (se o compasso for curto demais, 2)
    # cenas longas (pedido do dono): ~6–8 s, alinhadas a um número inteiro de compassos
    c = compasso(mp3)
    cena = cfg.get("cena") or c * max(1, round(7.0 / c))
    n = int(np.ceil(dur / cena))
    reg_cl = os.path.join(RAIZ, "producao", "clipes_usados.txt")
    usos = {}
    for l in open(reg_cl, encoding="utf-8") if os.path.exists(reg_cl) else []:
        p = l.split()
        if p and not p[0].startswith("#"): usos[p[0]] = set(p[1:])
    outros = {k for k, v in usos.items() if v - {nome[:3]}}   # usados em OUTROS vídeos
    segs = None
    if cfg.get("clipes_longos"):   # formato novo (23/11): poucos clipes 4K, cada um inteiro numa cena longa, sem cortes
        plano, t = [], 0.0
        for f in cfg["clipes_longos"]:
            sat = f.endswith("!sat"); f = f[:-4] if sat else f   # "!sat": cor bem saturada (trânsito, pedido do dono 3/12)
            f, _, ini_c = f.partition("@")   # "arquivo.mp4@55" começa o clipe no segundo 55
            ini_c = float(ini_c or 0.3)
            f = f if os.path.isabs(f) else os.path.join(RAIZ, f)
            d = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f, capture_output=True, text=True).stdout)
            if t >= dur: break
            usa = min(d - ini_c - 0.3, dur - t + 0.1); plano.append(("px-" + os.path.splitext(os.path.basename(f))[0], f, ini_c, usa, sat)); t += usa
        if t < dur: raise SystemExit(f"clipes_longos cobrem só {t:.1f}s de {dur:.1f}s")
        fontes = [(v, f, "longo") for v, f, _, _, _ in plano]; segs = plano
    elif cfg.get("clipes_locais"):   # vídeos fornecidos pelo dono: corta cada um em pedaços de 1 cena, intercalados
        porfile = []
        for f in cfg["clipes_locais"]:
            d = float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f, capture_output=True, text=True).stdout)
            vid = "tk-" + os.path.splitext(os.path.basename(f))[0]
            porfile.append([(vid, f, round(s0, 2)) for s0 in np.arange(0.2, d - cena - 0.1, cena)] or [(vid, f, 0.0)])
        segs = [x for grupo in __import__("itertools").zip_longest(*porfile) for x in grupo if x]
        fontes = [(v, f, "local") for v, f in dict.fromkeys((v, f) for v, f, _ in segs)]
    else:
        fontes = clipes(cfg["buscas"], n, cena, cfg.get("evitar", []), outros)
    # capa nunca repete (pedido do dono): o 1º clipe não pode ter sido capa de outro vídeo
    reg = os.path.join(RAIZ, "producao", "capas_usadas.txt")
    usadas = {}
    for l in open(reg, encoding="utf-8") if os.path.exists(reg) else []:
        p = l.split()
        if p and not p[0].startswith("#"): usadas[p[0]] = set(p[1:])
    num = nome[:3]
    livre = lambda i: not (usadas.get(str(i), set()) - {num})
    if cfg.get("capa_clipe") and not livre(cfg["capa_clipe"]):
        raise SystemExit(f'capa_clipe {cfg["capa_clipe"]} já foi capa de {usadas[str(cfg["capa_clipe"])]}')
    if not cfg.get("capa_clipe") and not segs:
        k = next((i for i, x in enumerate(fontes) if livre(x[0])), None)
        if k is None:
            extra = [x for x in clipes(cfg["buscas"], n + 12, cena, cfg.get("evitar", []), outros) if livre(x[0])]
            if not extra: raise SystemExit("nenhum clipe livre para a capa")
            fontes = [extra[0]] + [x for x in fontes if x[0] != extra[0][0]][:n - 1]
        elif k: fontes.insert(0, fontes.pop(k))
    if cfg.get("capa_clipe"):   # clipe escolhido para a capa (1º quadro)
        f = os.path.join(CACHE, f'{cfg["capa_clipe"]}.mp4')
        if os.path.exists(f): fontes = [(str(cfg["capa_clipe"]), f, "capa")] + [x for x in fontes if str(x[0]) != str(cfg["capa_clipe"])][:n - 1]
    if not fontes: raise SystemExit("nenhum clipe encontrado")
    partes = []
    if cfg.get("clipes_longos"):
        for k, (vid, f, ini, t, sat) in enumerate(segs):
            out = os.path.join(tmp, f"c{k:02d}.mp4"); nq = int(t * FPS)
            sh("ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ini:.2f}", "-t", f"{t:.3f}", "-i", f, "-an",
               "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                      f"zoompan=z='1+{0.06 / max(nq, 1):.7f}*on':d=1:s={W}x{H}:fps={FPS},"
                      f"{GRADE if sat else (cfg.get('grade') or GRADE_4K)},format=yuv420p", "-r", str(FPS), out)
            partes.append(out)
        n = 0
    for k in range(n):
        if segs:   # 2ª volta pelos mesmos pedaços: espelhado, para não parecer repetido
            vid, f, ini = segs[k % len(segs)]; extra = "hflip," if (k // len(segs)) % 2 else ""
        else:
            vid, f, q = fontes[k % len(fontes)]; ini = 0.5 + (k // len(fontes)) * (cena + 0.5); extra = ""
        out = os.path.join(tmp, f"c{k:02d}.mp4")
        sh("ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ini:.2f}", "-t", f"{cena:.3f}", "-i", f, "-an",
           "-vf", f"{extra}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                  f"zoompan=z='1+0.0006*on':d=1:s={W}x{H}:fps={FPS},"
                  f"{cfg.get('grade') or GRADE},format=yuv420p",
           "-r", str(FPS), out)
        partes.append(out)
    lista = os.path.join(tmp, "fundo.txt")
    open(lista, "w").write("".join(f"file '{p}'\n" for p in partes))
    fundo = os.path.join(tmp, "fundo.mp4")
    sh("ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", fundo)

    # junta tudo; áudio no padrão das redes (-14 LUFS)
    pasta_v = os.path.join(RAIZ, "videos"); os.makedirs(pasta_v, exist_ok=True)
    mp4 = os.path.join(pasta_v, nome + ".mp4")
    sh("ffmpeg", "-y", "-loglevel", "error", "-i", fundo, "-i", mov, "-i", mp3,
       "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];[2:a]loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=out:st=%.2f:d=1.5[a]" % (dur - 1.5),
       "-map", "[v]", "-map", "[a]", "-t", f"{dur:.2f}", "-c:v", "libx264", "-crf", "23", "-preset", "medium",
       "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", mp4)
    sh("ffmpeg", "-y", "-loglevel", "error", "-ss", "0.3", "-i", mp4, "-frames:v", "1", "-vf", "scale=540:-1", "-q:v", "4", os.path.join(pasta_v, nome + ".jpg"))
    tags = cfg.get("hashtags") or ["#versiculododia", "#musicagospel", "#trapgospel", "#fe", "#biblia"]
    credito = ""   # sem crédito na legenda (pedido do dono, 16/11)
    open(os.path.join(pasta_v, nome + ".txt"), "w", encoding="utf-8").write(cfg.get("legenda", "").strip() + credito + "\n\n" + " ".join(tags[:5]) + "\n")
    json.dump({"duracao": round(dur, 1), "letra_na_tela": " ".join(t for _, _, t in ws), "palavras": [[round(a, 2), round(b, 2), t] for a, b, t in ws], "clipes": [f"{'coverr' if str(v).startswith('cv-') else 'pixabay'}:{v} ({q})" for v, _, q in fontes]}, open(os.path.join(pasta_v, nome + ".json"), "w"))
    # registra os clipes deste vídeo (evita repetir nos próximos)
    usos = {k: v - {nome[:3]} for k, v in usos.items()}
    for x in fontes: usos.setdefault(str(x[0]), set()).add(nome[:3])
    with open(reg_cl, "w", encoding="utf-8") as f:
        f.write("# id do clipe Pixabay -> vídeos em que apareceu. O gerador evita repetir clipes entre vídeos.\n")
        for k, v in sorted(((k, v) for k, v in usos.items() if v), key=lambda x: (min(x[1]), x[0])): f.write(f"{k} {' '.join(sorted(v))}\n")
    repetidos = [str(x[0]) for x in fontes if str(x[0]) in outros]
    if repetidos: print("aviso: clipes já usados em outros vídeos (faltaram inéditos):", ", ".join(repetidos))
    # registra a capa deste vídeo
    cid = str(fontes[0][0]); usadas = {k: v - {num} for k, v in usadas.items()}; usadas = {k: v for k, v in usadas.items() if v}
    usadas.setdefault(cid, set()).add(num)
    with open(reg, "w", encoding="utf-8") as f:
        f.write("# id do clipe Pixabay usado como CAPA (1º quadro) -> vídeo(s). Nunca repetir uma capa.\n")
        for k, v in sorted(usadas.items(), key=lambda x: min(x[1])): f.write(f"{k} {' '.join(sorted(v))}\n")
    print(f"ok: {mp4} ({dur:.1f}s, {len(ws)} palavras, {len(fontes)} clipes, capa {cid})")
    import shutil; shutil.rmtree(tmp, ignore_errors=True)   # temporários ocupam ~200 MB por vídeo


if __name__ == "__main__":
    for c in sys.argv[1:]: gerar(c)
