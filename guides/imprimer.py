#!/usr/bin/env python3
"""Fabrique les PDF des deux guides gratuits : python3 guides/imprimer.py
guide-sommeil.html contient des repères ({sommaire}, {respiration}, {vente}…) remplacés ici."""
import re
from pathlib import Path
from playwright.sync_api import sync_playwright

ICI = Path(__file__).resolve().parent
VENTE = "https://lp.contactapaisement-mental.fr/accesformation"
MOIS = """Une journée sans notifications inutiles|30 minutes de marche en plein air|Écrans coupés 1 h avant le coucher|Écrire tes pensées du soir sur papier|3 minutes de respiration calme
Réduire café et sucre après 16 h|5 minutes à ne rien faire|Noter 3 points positifs de la journée|Moins de réseaux sociaux ce soir|Installer une routine du soir simple
20 minutes de mouvement dans la journée|Repérer ce qui alourdit tes journées|Choisir 3 tâches pour demain matin|Écouter une méditation guidée|Un dîner léger, loin du coucher
Désencombrer un petit espace de vie|Couper les sujets stressants après 17 h|10 respirations lentes avant de dormir|Réduire l'alcool ce soir|Écrire une phrase qui te motive
Un étirement doux de 5 minutes|Masser tes épaules et ta nuque|Échanger 5 minutes avec quelqu'un de confiance|Visualiser un endroit qui t'apaise|Relire ce qui a bien marché cette semaine
10 minutes de respiration lente|Repenser à 3 réussites récentes|Revenir à ton endroit apaisant|Te répéter 2 ou 3 phrases qui te font du bien|Noter tes progrès sur ces 30 jours"""


def insecables(t):
    t = re.sub(r"(\d) (min|minutes|h|s|°C|jours|soirs|secondes|fois|mois|heures|cycles)\b", r"\1&nbsp;\2", t)
    for a, b in ((" ?", "&nbsp;?"), (" :", "&nbsp;:"), (" !", "&nbsp;!"), (" ;", "&nbsp;;"), ("« ", "«&nbsp;"), (" »", "&nbsp;»")):
        t = t.replace(a, b)
    return t


def guide_sommeil():
    tete, corps = (ICI / "guide-sommeil.html").read_text(encoding="utf-8").split("</head>", 1)
    pages = re.split(r'(?=<section class="page)', corps)
    valeurs, lignes = {"vente": VENTE}, []
    for n, p in enumerate(pages[1:], 1):
        m = re.search(r'data-titre="([^"]+)" data-cle="(\w+)"', p)
        if m:
            valeurs[m[2]] = str(n)
            lignes.append(f"<li><span>{m[1]}</span><span>{n}</span></li>")
            if m[2] == "pensees":
                lignes.append(f"<li><span>Exercice 4 : vider sa tête sur papier</span><span>{n}</span></li>")
        if n > 1:
            pages[n] = p.replace("</section>", f'<div class="pied"><span>Quand le cerveau refuse de dormir</span><span>{n}</span></div></section>')
    valeurs["sommaire"] = "".join(lignes)
    valeurs["mois"] = "".join(f"<div><b>{i}</b>{a}</div>" for i, a in enumerate(re.split(r"[|\n]", MOIS), 1))
    corps = re.sub(r"\{(\w+)\}", lambda m: valeurs[m[1]], "".join(pages))
    return tete + "</head>" + re.sub(r">[^<]+<", lambda m: insecables(m[0]), corps)


def guide_cortisol():
    tete, corps = (ICI / "guide-cortisol-7-jours.html").read_text(encoding="utf-8").split("</head>", 1)
    return tete + "</head>" + re.sub(r">[^<]+<", lambda m: insecables(m[0]), corps)


MARGES = """()=>[...document.querySelectorAll('.page')].map(p=>{const r=p.getBoundingClientRect(),f=p.querySelector('.pied'),
l=f?f.getBoundingClientRect().top:r.bottom;let m=0;p.querySelectorAll('*').forEach(e=>{if(!e.closest('.pied,.marque'))m=Math.max(m,e.getBoundingClientRect().bottom)});
return Math.round((l-m)/3.78)})"""

with sync_playwright() as p:
    nav = p.chromium.launch()
    page = nav.new_page(viewport={"width": 794, "height": 1123})
    for nom, contenu in (("guide-sommeil", guide_sommeil()), ("guide-cortisol-7-jours", guide_cortisol())):
        tmp = ICI / f".{nom}.tmp.html"
        tmp.write_text(contenu, encoding="utf-8")
        page.goto(tmp.as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(500)
        print(nom, "marge restante par page (mm) :", page.evaluate(MARGES))
        page.pdf(path=str(ICI / f"{nom}.pdf"), format="A4", print_background=True, prefer_css_page_size=True, tagged=True)
        tmp.unlink()
    page.goto("about:blank")
    nav.close()
