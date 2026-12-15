"""Construit les pages du site Trackcover à partir de modele.html et textes.json.

Produit, à la racine du dépôt trackcover-site :
  index.html (français), en/index.html, es/index.html, pt/index.html, de/index.html,
  les pages Confidentialité et Conditions d'utilisation des 5 langues (textes dans
  _outils\textes_legaux.py, chemins dans TL.CHEMINS), sitemap.xml et robots.txt.

Utilisation (depuis C:\\dev\\trackcover-site) :
  python _outils\\construire.py

Les textes se modifient dans _outils\\textes.json (une entrée par langue) ; l'adresse du
formulaire Brevo de chaque langue se met dans "_reglages" → "brevo_form_urls" (un formulaire
par langue, décision du 13/12/2026 ; une langue sans adresse affiche « bientôt »). Ne pas modifier les index.html
à la main : ils sont réécrits à chaque construction.

Questions facultatives de la liste d'attente (décision du 14/12/2026, option (b), puis option 1 du 15/12/2026) :
pour les langues listées dans "_reglages" → "brevo_questions" (celles dont le formulaire Brevo a reçu les 8
champs), un clic sur le bouton affiche aussitôt les questions sur la même page, sans redemander l'adresse ;
l'inscription part UNE seule fois vers Brevo (un seul mail de confirmation) : au clic sur « Envoyer » (avec les
réponses), sur « Passer », ou quand la personne quitte ou masque la page (adresse seule). Valeurs envoyées :
numéros des catégories Brevo, liste JSON pour les choix multiples (fiche trackcover-brevo-questions-2026-12-14).
Le pays est la première question ; les listes Sites et Messageries suivent le pays choisi (LISTES_PAYS, 15/12/2026).
Anti-doublon (15/12/2026) : une adresse déjà envoyée depuis ce navigateur depuis moins de 30 minutes n'est pas
renvoyée (chaque envoi déclenche un mail de confirmation Brevo) ; message « deja ». Le navigateur ne garde qu'une
empreinte de l'adresse et l'heure (localStorage « trackcover-envois »), jamais l'adresse elle-même.
"""
import datetime
import html
import json
import pathlib
import re

import textes_legaux as TL

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parent
SITE = "https://trackcover.app"
LANGUES = ["fr", "en", "es", "pt", "de"]           # la première est servie à la racine
LOCALES = {"fr": "fr_FR", "en": "en_US", "es": "es_ES", "pt": "pt_PT", "de": "de_DE"}
MESSAGES = ["e_mail", "e_accord", "ok", "bientot", "erreur", "deja"]

FORMULAIRE = """<form class="attente" novalidate>
      <input type="email" name="EMAIL" autocomplete="email" required placeholder="{{ph}}" aria-label="E-mail">
      <button type="submit">{{bouton}}</button>
      <label class="accord"><input type="checkbox" name="OPT_IN" value="1" required> <span>{{{accord}}}</span></label>
      <div class="piege" aria-hidden="true"><input type="text" name="email_address_check" tabindex="-1" autocomplete="off"></div>
      <p class="message" role="status" aria-live="polite"></p>
    </form>[[QUESTIONS]]"""

# Choix multiples : (valeur Brevo exacte, libellé affiché). None = « Autre » traduit. Les valeurs doivent rester
# identiques à celles des attributs Brevo MESSAGERIES et SITES (ajoutées le 15/12/2026, fiche brevo-questions, § 8).
MESSAGERIES = [("Gmail", "Gmail"), ("Outlook-Hotmail-Live", "Outlook / Hotmail / Live"), ("Orange-Wanadoo", "Orange / Wanadoo"),
               ("SFR-Neuf", "SFR / Neuf"), ("Free", "Free"), ("laposte.net", "laposte.net"), ("iCloud", "iCloud"),
               ("Yahoo-AOL", "Yahoo / AOL"), ("Proximus", "Proximus"), ("Telenet", "Telenet"), ("Bluewin", "Bluewin"),
               ("BT", "BT"), ("Sky", "Sky"), ("GMX-Web.de", "GMX / Web.de"), ("T-Online", "T-Online"), ("Sapo", "Sapo"),
               ("UOL-BOL-Terra", "UOL / BOL / Terra"), ("Autre", None)]
SITES = [("Amazon", "Amazon"), ("AliExpress-Temu-Shein", "AliExpress / Temu / Shein"), ("Vinted", "Vinted"),
         ("Leboncoin", "Leboncoin"), ("Cdiscount", "Cdiscount"), ("Fnac-Darty", "Fnac / Darty"), ("eBay", "eBay"),
         ("Etsy", "Etsy"), ("Walmart", "Walmart"), ("Target", "Target"), ("Argos", "Argos"), ("ASOS", "ASOS"),
         ("Kleinanzeigen", "Kleinanzeigen"), ("Zalando", "Zalando"), ("Otto", "Otto"), ("Wallapop", "Wallapop"),
         ("El Corte Inglés", "El Corte Inglés"), ("OLX", "OLX"), ("Worten", "Worten"), ("Mercado Libre", "Mercado Libre"),
         ("Shopee", "Shopee"), ("Magalu", "Magalu"), ("Falabella", "Falabella"), ("Tokopedia", "Tokopedia"),
         ("Lazada", "Lazada"), ("TikTok Shop", "TikTok Shop"), ("Bol.com", "Bol.com"),
         ("2dehands-2ememain", "2dehands / 2ememain"), ("Digitec-Galaxus", "Digitec / Galaxus"), ("Ricardo", "Ricardo"),
         ("Liverpool", "Liverpool"), ("Coppel", "Coppel"), ("Tiendanube", "Tiendanube"), ("Éxito", "Éxito"),
         ("Autre", None)]
LIBELLES_LANGUE = {"pt": {"Mercado Libre": "Mercado Livre"}}   # affichage seulement ; la valeur envoyée ne change pas

# Listes Sites et Messageries selon le pays choisi (numéro Brevo de PAYS ; décision de R du 15/12/2026, fiche
# brevo-questions § 7). « Autre » est toujours ajouté à la fin. Les choix restent dans l'ordre indiqué.
_AMSUD = (["Mercado Libre", "AliExpress-Temu-Shein", "Amazon"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL"])
_MONDE = (["Amazon", "AliExpress-Temu-Shein", "eBay", "Etsy"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL", "iCloud"])
LISTES_PAYS = {
    1: (["Amazon", "AliExpress-Temu-Shein", "Vinted", "Leboncoin", "Cdiscount", "Fnac-Darty"],
        ["Gmail", "Outlook-Hotmail-Live", "Orange-Wanadoo", "SFR-Neuf", "Free", "laposte.net", "iCloud", "Yahoo-AOL"]),
    2: (["Amazon", "Bol.com", "Vinted", "2dehands-2ememain", "AliExpress-Temu-Shein"],
        ["Gmail", "Outlook-Hotmail-Live", "Proximus", "Telenet"]),
    3: (["Digitec-Galaxus", "Ricardo", "Zalando", "Amazon", "AliExpress-Temu-Shein"], ["Gmail", "Outlook-Hotmail-Live", "Bluewin"]),
    4: (["Amazon", "Walmart", "eBay", "Etsy", "AliExpress-Temu-Shein"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL", "iCloud"]),
    5: (["Amazon", "OLX", "Vinted", "Worten", "AliExpress-Temu-Shein"], ["Gmail", "Outlook-Hotmail-Live", "Sapo"]),
    6: (["Mercado Libre", "Shopee", "Amazon", "Magalu", "AliExpress-Temu-Shein"], ["Gmail", "Outlook-Hotmail-Live", "UOL-BOL-Terra"]),
    7: (["Amazon", "Wallapop", "Vinted", "El Corte Inglés", "Zalando", "AliExpress-Temu-Shein"],
        ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL"]),
    8: (["Amazon", "eBay", "Kleinanzeigen", "Zalando", "Otto", "Vinted"], ["Gmail", "Outlook-Hotmail-Live", "GMX-Web.de", "T-Online"]),
    9: (["Amazon", "Walmart", "Target", "eBay", "Etsy", "AliExpress-Temu-Shein"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL", "iCloud"]),
    10: (["Amazon", "eBay", "Argos", "ASOS", "Vinted", "Etsy"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL", "iCloud", "BT", "Sky"]),
    11: (["Mercado Libre", "Falabella", "AliExpress-Temu-Shein", "Amazon"], ["Gmail", "Outlook-Hotmail-Live"]),
    12: (["Shopee", "Tokopedia", "Lazada", "TikTok Shop"], ["Gmail", "Yahoo-AOL"]),
    13: _MONDE,
    14: (["Mercado Libre", "Amazon", "Liverpool", "Coppel", "AliExpress-Temu-Shein"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL"]),
    15: (["Mercado Libre", "Tiendanube", "AliExpress-Temu-Shein", "Amazon"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL"]),
    16: (["Mercado Libre", "Falabella", "Éxito", "AliExpress-Temu-Shein", "Amazon"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL"]),
    17: (["Mercado Libre", "Falabella", "AliExpress-Temu-Shein", "Amazon"], ["Gmail", "Outlook-Hotmail-Live", "Yahoo-AOL"]),
    18: _AMSUD, 19: _AMSUD, 20: _AMSUD, 21: _AMSUD, 22: _AMSUD,
}
# Listes affichées tant qu'aucun pays n'est choisi : pays principal de la page (13 = liste internationale pour l'anglais,
# qui sert à la fois les États-Unis, le Royaume-Uni et l'Indonésie). PROPOSITION de Claude, à confirmer par R.
PAYS_PAR_DEFAUT = {"fr": 1, "en": 13, "es": 7, "pt": 5, "de": 8}
PAYS_AUTRE = 13


def _cle_tri(texte):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", texte.casefold()) if unicodedata.category(c) != "Mn")


def listes_par_pays():
    """Contrôle et forme JSON des listes (lue par la page). Erreur si une valeur n'existe pas dans Brevo."""
    connues_s, connues_m = {v for v, _ in SITES}, {v for v, _ in MESSAGERIES}
    sortie = {}
    for num, (sites, mess) in LISTES_PAYS.items():
        inconnues = (set(sites) - connues_s) | (set(mess) - connues_m)
        if inconnues:
            raise SystemExit(f"Pays {num} : valeurs absentes de SITES / MESSAGERIES : {sorted(inconnues)}")
        sortie[str(num)] = {"SITES": sites + ["Autre"], "MESSAGERIES": mess + ["Autre"]}
    return sortie


def questions(q, lang):
    """Bloc des 8 questions facultatives (affiché après le clic, voir l'en-tête). Les valeurs sont celles de Brevo :
    texte exact pour les choix multiples, numéro (1, 2, 3…) pour les catégories, 1 pour la case bêta.
    Le pays vient en premier : la page n'affiche ensuite que les sites et messageries de ce pays (LISTES_PAYS)."""
    e = lambda x: html.escape(x, quote=True)
    trad = LIBELLES_LANGUE.get(lang, {})
    defaut = LISTES_PAYS[PAYS_PAR_DEFAUT[lang]]

    def cases(nom, titre, options, visibles):
        lignes = "".join(
            f'<label{"" if v in visibles else " hidden"}><input type="checkbox" data-groupe="{nom}" value="{e(v)}"> '
            f'{e(trad.get(v, l) if l else q["autre"])}</label>'
            for v, l in options)
        return f'<fieldset><legend>{e(titre)}</legend><div class="cases">{lignes}</div></fieldset>'

    def liste(nom, titre, libelles):
        opts = "".join(f'<option value="{i}">{e(l)}</option>' for i, l in enumerate(libelles, 1))
        return (f'<label class="liste">{e(titre)}<select name="{nom}"><option value="">{e(q["choisir"])}</option>'
                f'{opts}</select></label>')

    def liste_pays():
        if len(q["v_pays"]) != len(LISTES_PAYS):
            raise SystemExit(f"{lang} : v_pays a {len(q['v_pays'])} valeurs, LISTES_PAYS {len(LISTES_PAYS)}")
        paires = [(i, l) for i, l in enumerate(q["v_pays"], 1) if i != PAYS_AUTRE]
        paires.sort(key=lambda p: _cle_tri(p[1]))
        paires.append((PAYS_AUTRE, q["v_pays"][PAYS_AUTRE - 1]))      # « Autre » en dernier
        opts = "".join(f'<option value="{i}">{e(l)}</option>' for i, l in paires)
        return (f'<label class="liste">{e(q["pays"])}<select name="PAYS"><option value="">{e(q["choisir"])}</option>'
                f'{opts}</select></label>')

    source = ["Capoeira", "Facebook", "Instagram", "TikTok", q["v_bouche"], q["autre"]]
    donnees = e(json.dumps({"pays": listes_par_pays(), "defaut": str(PAYS_PAR_DEFAUT[lang])}, ensure_ascii=False,
                           separators=(",", ":")))
    return (f'\n    <div class="questions" hidden data-listes="{donnees}">'
            f'<p class="q-titre">{e(q["titre"])}</p><p class="q-intro">{e(q["intro"])}</p>'
            + liste_pays()
            + cases("MESSAGERIES", q["messageries"], MESSAGERIES, set(defaut[1]) | {"Autre"})
            + liste("TELEPHONE", q["telephone"], q["v_tel"])
            + liste("PROFIL", q["profil"], q["v_profil"])
            + liste("COMMANDES_MOIS", q["commandes"], q["v_cmd"])
            + cases("SITES", q["sites"], SITES, set(defaut[0]) | {"Autre"})
            + liste("SOURCE", q["source"], source)
            + f'<label class="beta"><input type="checkbox" name="BETA" value="1"> {e(q["beta"])}</label>'
            + f'<div class="q-boutons"><button type="button" class="q-envoyer">{e(q["envoyer"])}</button>'
            f'<button type="button" class="q-passer">{e(q["passer"])}</button></div>'
            '<p class="message" role="status" aria-live="polite"></p></div>')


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


GABARIT_LEGAL = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#2f4fb5">
<title>Trackcover — {titre}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Trackcover">
<meta property="og:title" content="Trackcover — {titre}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:image" content="https://trackcover.app/img/partage-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-96.png" sizes="96x96" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>
:root {{ --texte:#1e2430; --texte-2:#5b6170; --fond:#f7f6f3; --surface:#fff; --bord:#e4e1da; --marque:#2f4fb5;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", Arial, sans-serif; }}
@media (prefers-color-scheme: dark) {{ :root {{ --texte:#e8eaf0; --texte-2:#a3a8b5; --fond:#121419; --surface:#1b1e25; --bord:#2c303a; --marque:#8fa6ff; }} }}
body {{ margin:0; background:var(--fond); color:var(--texte); line-height:1.6; }}
main {{ max-width:760px; margin:0 auto; padding:24px 20px 64px; }}
header.haut {{ display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin:0 0 28px; }}
.logo {{ display:inline-flex; align-items:center; gap:10px; font-size:1.2rem; font-weight:700; color:var(--texte); text-decoration:none; }}
nav.langues {{ display:flex; gap:4px; font-size:.9rem; }}
nav.langues a {{ padding:4px 8px; border-radius:8px; text-decoration:none; color:var(--texte-2); font-weight:600; }}
nav.langues a[aria-current] {{ background:var(--surface); border:1px solid var(--bord); color:var(--texte); }}
h1 {{ font-size:2rem; margin:0 0 4px; }} h2 {{ font-size:1.2rem; margin:20px 0 8px; }}
.maj {{ color:var(--texte-2); margin:0 0 24px; }}
section.carte {{ background:var(--surface); border:1px solid var(--bord); border-radius:14px; padding:4px 22px 18px; margin:18px 0; }}
a {{ color:var(--marque); }} ul {{ padding-left:20px; }} li {{ margin:4px 0; }}
footer.bas {{ margin-top:40px; padding-top:20px; border-top:1px solid var(--bord); color:var(--texte-2); font-size:.95rem; text-align:center; }}
</style>
</head>
<body>
<main>
<header class="haut">
<a class="logo" href="{accueil_url}" translate="no"><svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#2f4fb5"/><path d="M4.8 14.2 16 7.6l11.2 6.6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M16 12.4 23.2 16.1 16 19.8 8.8 16.1Z" fill="#fff"/><path d="M8.8 16.1 16 19.8v6.9l-7.2-3.7Z" fill="#dfe5ff"/><path d="M23.2 16.1 16 19.8v6.9l7.2-3.7Z" fill="#b9c6fb"/><path d="M12.4 14.25 19.6 17.95" stroke="#2f4fb5" stroke-width="1.3"/></svg>Trackcover</a>
<nav class="langues" aria-label="{langue}" translate="no">{langues}</nav>
</header>
<article>
<h1>{titre}</h1>
<p class="maj">{maj}</p>
<p>{intro}</p>
{sections}
</article>
<footer class="bas"><a href="{accueil_url}">{accueil}</a> · <a href="{conf_url}">{conf}</a> · <a href="{cgu_url}">{cgu}</a> · <a href="mailto:contact@trackcover.app">contact@trackcover.app</a></footer>
</main>
</body>
</html>
"""


def construire_legales(textes):
    """Écrit les pages Confidentialité et Conditions d'utilisation des 5 langues ; renvoie les entrées du sitemap."""
    jour = datetime.date.today().isoformat()
    entrees = []
    for sorte in ("conf", "cgu"):
        alternates = "\n".join(
            f'<link rel="alternate" hreflang="{l}" href="{SITE}{TL.CHEMINS[l][sorte]}">' for l in LANGUES
        ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{TL.CHEMINS["fr"][sorte]}">'
        for lang in LANGUES:
            t = TL.TEXTES[lang]
            ui, page = t["ui"], t[sorte]
            gpol = f"https://developers.google.com/terms/api-services-user-data-policy?hl={lang}"

            def lier(texte):
                return (texte.replace("{CONF}", TL.CHEMINS[lang]["conf"]).replace("{CGU}", TL.CHEMINS[lang]["cgu"])
                        .replace("{GPOL}", gpol))

            sections = "\n".join(f'<section class="carte">\n<h2>{titre}</h2>\n{lier(corps)}\n</section>'
                                 for titre, corps in page["sections"])
            langues = "".join(
                f'<a href="{TL.CHEMINS[l][sorte]}" hreflang="{l}" lang="{l}" title="{textes[l]["nom"]}"'
                + (' aria-current="page"' if l == lang else "") + f">{l.upper()}</a>"
                for l in LANGUES
            )
            date = (TL.MAJ_CONF if sorte == "conf" else TL.MAJ_CGU)[lang]
            html_page = GABARIT_LEGAL.format(
                lang=lang, titre=page["titre"], desc=html.escape(page["desc"], quote=True),
                url=SITE + TL.CHEMINS[lang][sorte], alternates=alternates, og_locale=LOCALES[lang],
                accueil_url=chemin(lang), accueil=ui["accueil"], langue=ui["langue"], langues=langues,
                maj=ui["maj"].format(date=date), intro=lier(page["intro"]), sections=sections,
                conf_url=TL.CHEMINS[lang]["conf"], conf=ui["conf"], cgu_url=TL.CHEMINS[lang]["cgu"], cgu=ui["cgu"])
            sortie = RACINE / TL.CHEMINS[lang][sorte].strip("/") / "index.html"
            sortie.parent.mkdir(parents=True, exist_ok=True)
            sortie.write_text(html_page, encoding="utf-8", newline="\n")
            print("écrit", sortie.relative_to(RACINE))
        liens = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{TL.CHEMINS[l][sorte]}"/>' for l in LANGUES
        ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{TL.CHEMINS["fr"][sorte]}"/>'
        entrees += [f"  <url>\n    <loc>{SITE}{TL.CHEMINS[l][sorte]}</loc>\n    <lastmod>{jour}</lastmod>\n{liens}\n  </url>"
                    for l in LANGUES]
    return entrees


def main():
    textes = json.loads((ICI / "textes.json").read_text(encoding="utf-8"))
    reglages = textes.pop("_reglages", {})
    brevo_par_langue = reglages.get("brevo_form_urls", {})
    avec_questions = set(reglages.get("brevo_questions", []))
    modele = (ICI / "modele.html").read_text(encoding="utf-8")

    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE}{chemin(l)}">' for l in LANGUES
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    suggestions = {l: {"texte": textes[l]["suggere"], "url": chemin(l)} for l in LANGUES}

    for lang in LANGUES:
        t = dict(textes[lang])
        q = t.pop("questions", None)
        url = SITE + chemin(lang)
        t.update(lang=lang, url=url, chemin=chemin(lang), og_locale=LOCALES[lang],
                 cgu=TL.TEXTES[lang]["ui"]["cgu"], cgu_url=TL.CHEMINS[lang]["cgu"])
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
        page = page.replace("[[QUESTIONS]]", questions(q, lang) if (lang in avec_questions and q) else "")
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
    entrees += construire_legales(textes)
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(entrees) + "\n</urlset>\n")
    (RACINE / "sitemap.xml").write_text(sitemap, encoding="utf-8", newline="\n")
    (RACINE / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print("écrit sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
