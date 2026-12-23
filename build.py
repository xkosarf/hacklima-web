#!/usr/bin/env python3
"""Doplní údaje z config.json do site/ a výsledok uloží do dist/.

python3 build.py            ostrý build, skončí chybou, ak v configu niečo chýba
python3 build.py --preview  náhľad, chýbajúce údaje zobrazí ako [NÁZOV]
"""
import hashlib, html, json, re, shutil, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

root = Path(__file__).parent
preview = "--preview" in sys.argv
config = {k: v.strip() for k, v in json.loads((root / "config.json").read_text("utf-8")).items()}

missing = [k for k, v in config.items() if not v]
if missing and not preview:
    sys.exit("V config.json chýba: " + ", ".join(missing))
values = {k: v or f"[{k}]" for k, v in config.items()}
values["PHONE_LINK"] = re.sub(r"[^\d+]", "", config["PHONE"])


# Odznak sa zobrazí, len keď je jeho obrázok v site/badges/. Inak sa použije neutrálna ikona.
def cert(c):
    e = html.escape
    image = c["image"] if c["image"] and (root / "site/badges" / c["image"]).is_file() else "certifikat.svg"
    link = f' · <a href="{e(c["url"])}">Overiť</a>' if c["url"] else ""
    return (f'      <li><img src="/badges/{e(image)}" alt="" width="88" height="88" loading="lazy">'
            f'<div><strong>{e(c["name"])}</strong><span>{e(c["issuer"])}{link}</span></div></li>')


certs = "\n".join(cert(c) for c in json.loads((root / "certs.json").read_text("utf-8")))

logo = (root / "logo.svg").read_text("utf-8")

dist = root / "dist"
shutil.rmtree(dist, ignore_errors=True)
shutil.copytree(root / "site", dist)
# Verzia v adrese štýlov: po zmene si ich prehliadač stiahne hneď, nie až po vypršaní cache.
css = hashlib.sha256((dist / "style.css").read_bytes()).hexdigest()[:8]
for page in dist.glob("*.html"):
    text = re.sub(r"\{\{(\w+)\}\}", lambda m: html.escape(values[m[1]]), page.read_text("utf-8").replace("{{CERTS}}", certs)
                  .replace("{{LOGO}}", logo)
                  .replace("/style.css", f"/style.css?v={css}"))
    page.write_text(text, "utf-8")

# RFC 9116. Platnosť je 11 mesiacov od buildu, takže web aspoň raz za rok treba znova nasadiť.
expires = (datetime.now(timezone.utc) + timedelta(days=330)).strftime("%Y-%m-%dT00:00:00Z")
(dist / ".well-known").mkdir()
(dist / ".well-known/security.txt").write_text(
    f"Contact: mailto:{values['EMAIL']}\nExpires: {expires}\n"
    "Preferred-Languages: sk, en\nCanonical: https://hacklima.sk/.well-known/security.txt\n", "utf-8")
print("Hotovo: dist/" + (f" (náhľad, chýba {', '.join(missing)})" if missing else ""))
