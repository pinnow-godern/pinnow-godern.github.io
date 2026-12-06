# Lädt freie Fotos aus Wikimedia-Commons-Kategorien (1600 px) samt Urheber/Lizenz nach research/assets/commons/
import json, urllib.request, urllib.parse, re, sys, pathlib
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "pinnow-dorfseite/0.1 (welf@wustlich.de)"}
def q(**p):
    p.update(format="json")
    return json.load(urllib.request.urlopen(urllib.request.Request(API + "?" + urllib.parse.urlencode(p), headers=UA)))
cats = ["Category:Dorfkirche Pinnow (bei Schwerin)", "Category:Flugplatz Pinnow", "Category:Godern",
        "Category:Pinnower See (Sternberger Seenlandschaft)", "Category:Cultural heritage monuments in Pinnow (bei Schwerin)",
        "Category:Pinnow (bei Schwerin)", "Category:Petermännchen (Schwerin)"]
seen, files = set(), []
def walk(c, depth=0):
    if c in seen or depth > 2: return
    seen.add(c)
    for m in q(action="query", list="categorymembers", cmtitle=c, cmlimit=500)["query"]["categorymembers"]:
        t = m["title"]
        if t.startswith("Category:"): walk(t, depth + 1)
        elif re.search(r"\.(jpe?g|png|svg)$", t, re.I) and "Amtsgerichtsbezirke" not in t: files.append((c, t))
for c in cats: walk(c)
out = []
for c, t in dict((t, (c, t)) for c, t in files).values():
    ii = q(action="query", titles=t, prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth=1600)["query"]["pages"]
    info = list(ii.values())[0]["imageinfo"][0]; md = info["extmetadata"]
    g = lambda k: re.sub(r"<[^>]+>", "", md.get(k, {}).get("value", "")).strip()
    lic = g("LicenseShortName")
    if not re.search(r"CC BY|CC0|Public domain|gemeinfrei|PD", lic, re.I): continue
    name = re.sub(r"[^\w.-]+", "_", t[5:])
    url = info.get("thumburl") or info["url"]
    pathlib.Path(name).exists() or pathlib.Path(name).write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA)).read())
    import time; time.sleep(0.5)
    out.append({"datei": name, "kategorie": c, "titel": t, "urheber": g("Artist"), "lizenz": lic,
                "seite": info["descriptionurl"], "beschreibung": g("ImageDescription")[:300], "breite": info["width"], "hoehe": info["height"]})
    print(name, "|", g("Artist")[:40], "|", lic, flush=True)
json.dump(out, open("commons.json", "w"), ensure_ascii=False, indent=1)
