# Sucht freie Fotos auf Wikimedia Commons per Suchbegriff und lädt die besten Treffer (1600 px) mit Lizenzangaben.
# Aufruf: python3 research/scripts/commons_suche.py "Suchbegriff" [anzahl]   (im Zielordner)
import json, urllib.request, urllib.parse, re, sys, pathlib, time
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "pinnow-dorfseite/0.1 (welf@wustlich.de)"}
def q(**p):
    p.update(format="json")
    return json.load(urllib.request.urlopen(urllib.request.Request(API + "?" + urllib.parse.urlencode(p), headers=UA)))
term, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 6
db = pathlib.Path("commons.json"); out = json.loads(db.read_text()) if db.exists() else []
have = {x["titel"] for x in out}
hits = q(action="query", list="search", srsearch=term + " filetype:bitmap", srnamespace=6, srlimit=n)["query"]["search"]
for h in hits:
    t = h["title"]
    if t in have: continue
    info = list(q(action="query", titles=t, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1600)["query"]["pages"].values())[0]["imageinfo"][0]
    md = info["extmetadata"]; g = lambda k: re.sub(r"<[^>]+>", "", md.get(k, {}).get("value", "")).strip()
    lic = g("LicenseShortName")
    if not re.search(r"CC BY|CC0|Public domain|gemeinfrei|PD", lic, re.I) or info["width"] < 1000: continue
    name = re.sub(r"[^\w.-]+", "_", t[5:])[:90]
    pathlib.Path(name).exists() or pathlib.Path(name).write_bytes(urllib.request.urlopen(urllib.request.Request(info.get("thumburl") or info["url"], headers=UA)).read())
    out.append({"datei": name, "suche": term, "titel": t, "urheber": g("Artist")[:80], "lizenz": lic, "seite": info["descriptionurl"], "breite": info["width"], "hoehe": info["height"]})
    print(name, "|", g("Artist")[:30], "|", lic, flush=True); time.sleep(0.5)
db.write_text(json.dumps(out, ensure_ascii=False, indent=1))
