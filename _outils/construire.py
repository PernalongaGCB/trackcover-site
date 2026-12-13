"""Construit les pages du site Trackcover à partir de modele.html et textes.json.

Produit, à la racine du dépôt trackcover-site :
  index.html (français), en/index.html, es/index.html, pt/index.html, de/index.html,
  sitemap.xml et robots.txt.

Utilisation (depuis C:\\dev\\trackcover-site) :
  python _outils\\construire.py

Les textes se modifient dans _outils\\textes.json (une entrée par langue) ; l'adresse du
formulaire Brevo de chaque langue se met dans "_reglages" → "brevo_form_urls" (un formulaire
par langue, décision du 13/12/2026 ; une langue sans adresse affiche « bientôt »). Ne pas modifier les index.html
à la main : ils sont réécrits à chaque construction.
"""
import datetime
import html
import json
import pathlib
import re

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent
SITE = "https://trackcover.app"
LANGUES = ["fr", "en", "es", "pt", "de"]           # la première est servie à la racine
LOCALES = {"fr": "fr_FR", "en": "en_US", "es": "es_ES", "pt": "pt_PT", "de": "de_DE"}
MESSAGES = ["e_mail", "e_accord", "ok", "bientot", "erreur"]

FORMULAIRE = """<form class="attente" novalidate>
      <input type="email" name="EMAIL" autocomplete="email" required placeholder="{{ph}}" aria-label="E-mail">
      <button type="submit">{{bouton}}</button>
      <label class="accord"><input type="checkbox" name="OPT_IN" value="1" required> <span>{{{accord}}}</span></label>
      <div class="piege" aria-hidden="true"><input type="text" name="email_address_check" tabindex="-1" autocomplete="off"></div>
      <p class="message" role="status" aria-live="polite"></p>
    </form>"""


def chemin(lang):
    return "/" if lang == LANGUES[0] else f"/{lang}/"


def remplir(gabarit, valeurs):
    def brut(m):
        return valeurs[m.group(1)]

    def echappe(m):
        return html.escape(valeurs[m.group(1)], quote=True)

    gabarit = re.sub(r"\{\{\{(\w+)\}\}\}", brut, gabarit)
    reste = re.sub(r"\{\{(\w+)\}\}", echappe, gabarit)
    if "{{" in reste:
        raise SystemExit("Clé manquante : " + re.search(r"\{\{\w+\}\}", reste).group(0))
    return reste


def main():
    textes = json.loads((ICI / "textes.json").read_text(encoding="utf-8"))
    reglages = textes.pop("_reglages", {})
    brevo_par_langue = reglages.get("brevo_form_urls", {})
    modele = (ICI / "modele.html").read_text(encoding="utf-8")

    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE}{chemin(l)}">' for l in LANGUES
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    suggestions = {l: {"texte": textes[l]["suggere"], "url": chemin(l)} for l in LANGUES}

    for lang in LANGUES:
        t = dict(textes[lang])
        url = SITE + chemin(lang)
        t.update(lang=lang, url=url, chemin=chemin(lang), og_locale=LOCALES[lang])
        jsonld = [
            {"@context": "https://schema.org", "@type": "Organization", "name": "Trackcover",
             "url": SITE + "/", "logo": SITE + "/apple-touch-icon.png", "email": "contact@trackcover.app"},
            {"@context": "https://schema.org", "@type": "WebSite", "name": "Trackcover", "url": url,
             "inLanguage": lang, "description": t["desc"]},
        ]
        langues = "".join(
            f'<a href="{chemin(l)}" hreflang="{l}" lang="{l}" title="{textes[l]["nom"]}"'
            + (' aria-current="page"' if l == lang else "") + f">{l.upper()}</a>"
            for l in LANGUES
        )
        page = modele
        page = page.replace("[[FORMULAIRE]]", FORMULAIRE)
        page = remplir(page, t)
        page = (page.replace("[[ALTERNATES]]", alternates)
                    .replace("[[JSONLD]]", json.dumps(jsonld, ensure_ascii=False, indent=1).replace("</", "<\\/"))
                    .replace("[[LANGUES]]", langues)
                    .replace("[[BREVO]]", (brevo_par_langue.get(lang) or "").strip())
                    .replace("[[MESSAGES]]", json.dumps({k: t[k] for k in MESSAGES}, ensure_ascii=False))
                    .replace("[[SUGGESTIONS]]", json.dumps(suggestions, ensure_ascii=False)))
        sortie = RACINE / chemin(lang).strip("/") / "index.html"
        sortie.parent.mkdir(parents=True, exist_ok=True)
        sortie.write_text(page, encoding="utf-8", newline="\n")
        print("écrit", sortie.relative_to(RACINE))

    jour = datetime.date.today().isoformat()
    liens = "\n".join(
        f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{chemin(l)}"/>' for l in LANGUES
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>'
    entrees = [
        f"  <url>\n    <loc>{SITE}{chemin(l)}</loc>\n    <lastmod>{jour}</lastmod>\n{liens}\n  </url>"
        for l in LANGUES
    ]
    entrees.append(f"  <url>\n    <loc>{SITE}/confidentialite/</loc>\n    <lastmod>{jour}</lastmod>\n  </url>")
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(entrees) + "\n</urlset>\n")
    (RACINE / "sitemap.xml").write_text(sitemap, encoding="utf-8", newline="\n")
    (RACINE / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print("écrit sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
