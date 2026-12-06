# Rendert die Orts-App gemeinde-pinnow.orts.app mit Headless-Chrome und sichert Text + Bild-URLs je Seite.
# Aufruf aus dem Repo-Wurzelverzeichnis: python3 research/scripts/crawl_ortsapp.py [weitere /pfade]
import json, re, html, subprocess, pathlib, sys

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BASE = "https://gemeinde-pinnow.orts.app"
OUT = pathlib.Path("research/quellen/gemeinde-pinnow.de")
scope = json.load(open(OUT / "scope.json"))

def render(url):
    r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=15000", "--dump-dom", url],
                       capture_output=True, text=True, timeout=120)
    return r.stdout

def text_of(dom):
    s = re.sub(r"<(script|style)[\s\S]*?</\1>", "", dom)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</(p|div|h\d|li|tr)>", "\n", s)
    t = html.unescape(re.sub(r"<[^>]+>", "", s))
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    for marker in ["Datenschutzerklärung\nNutzungsbedingungen"]:
        if marker in t:
            t = t[: t.index(marker)]
    if "Kalender\n" in t:
        t = t[t.index("Kalender\n") + 9 :]
    return t.strip()

def links_of(dom):
    imgs = sorted(set(re.findall(r'(?:src|href)="(https://[^"]+\.(?:jpe?g|png|webp|gif|pdf)[^"]*)"', dom, re.I)))
    files = sorted(set(re.findall(r'href="([^"]*/file/[0-9a-f-]{36}[^"]*)"', dom)))
    hrefs = sorted(set(re.findall(r'href="(/[^"#]+|https://gemeinde-pinnow\.orts\.app/[^"#]+)"', dom)))
    return imgs, files, hrefs

paths = sys.argv[1:] or (["/"] + [a["path"] for a in scope["chapters"][0]["staticArticles"]] + ["/events", "/news", "/pinnwand"])
idxf = OUT / "index.json"
index = json.load(open(idxf)) if idxf.exists() else []
for p in paths:
    dom = render(BASE + p)
    name = (p.strip("/") or "start").replace("/", "__")[:120]
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    (OUT / "html" / f"{name}.html").write_text(dom)
    imgs, files, hrefs = links_of(dom)
    (OUT / "text").mkdir(exist_ok=True)
    (OUT / "text" / f"{name}.md").write_text(f"<!-- Quelle: {BASE}{p} -->\n\n{text_of(dom)}\n")
    index = [e for e in index if e["path"] != p] + [{"path": p, "datei": f"text/{name}.md", "bilder": imgs, "dateien": files, "links": hrefs}]
    print(p, len(dom), len(imgs), flush=True)
    json.dump(index, open(idxf, "w"), ensure_ascii=False, indent=1)
