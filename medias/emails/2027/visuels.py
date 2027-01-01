#!/usr/bin/env python3
"""Deux schémas et l'image des fiches pour les e-mails 3, 4 et 5 : python3 medias/emails/2027/visuels.py
Fiches : pages 2, 3 et 8 du kit en PNG dans /home/claude/vues/em (pdftoppm -r 90)."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright
ICI = Path(__file__).resolve().parent
P = (ICI / "../../../site/contenu/polices").resolve().as_uri()
CSS = f"""<style>@font-face{{font-family:V;src:url({P}/vollkorn.woff2);font-weight:400 900}}@font-face{{font-family:A;src:url({P}/atkinson-hyperlegible-next.woff2);font-weight:200 800}}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;font-family:A;color:#2B4238;background:#fff}}svg{{display:block}}</style>"""
cercle = CSS + """<svg width="1200" height="1060" viewBox="0 0 1200 1060"><rect width="1200" height="1060" fill="#F0F8F5"/>
<defs><marker id="f" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 10 5 0 10z" fill="#23664B"/></marker></defs>
<g fill="none" stroke="#23664B" stroke-width="9" stroke-linecap="round" marker-end="url(#f)">
<path d="M815 185 A330 330 0 0 1 925 335"/><path d="M925 625 A330 330 0 0 1 815 765"/><path d="M385 765 A330 330 0 0 1 275 625"/><path d="M275 335 A330 330 0 0 1 385 185"/></g>
<g font-family="V" font-weight="700" font-size="56" fill="#1D362D" text-anchor="middle">
<text x="600" y="120">« Il faut que</text><text x="600" y="184">je dorme »</text>
<text x="975" y="465">Le corps reste</text><text x="975" y="529">en alerte</text>
<text x="600" y="795">Le mental</text><text x="600" y="859">s'active</text>
<text x="215" y="465">Le sommeil</text><text x="215" y="529">recule</text></g>
<rect y="930" width="1200" height="130" fill="#1D362D"/><text x="600" y="1012" text-anchor="middle" font-family="A" font-weight="700" font-size="46" fill="#FFD166">Pour en sortir : calmer le corps d'abord</text></svg>"""
courbes = CSS + """<svg width="1200" height="900" viewBox="0 0 1200 900"><rect width="1200" height="900" fill="#F0F8F5"/>
<path d="M90 90 V760 H1130" fill="none" stroke="#9DB8AD" stroke-width="4"/>
<g font-family="A" font-size="38" fill="#4A6459"><text x="110" y="115">Plus calme</text><text x="1125" y="815" text-anchor="end">Les soirs qui passent</text></g>
<path d="M110 690 C160 680 175 470 235 470 S310 680 370 685 S470 520 520 520 S600 690 660 690 S760 500 815 500 S900 680 960 685 S1060 620 1100 600" fill="none" stroke="#E0A92B" stroke-width="10" stroke-linecap="round"/>
<path d="M110 700 C260 680 330 590 450 560 S640 480 740 400 S960 270 1100 215" fill="none" stroke="#23664B" stroke-width="14" stroke-linecap="round"/>
<g font-family="V" font-weight="700" font-size="52"><text x="1000" y="170" text-anchor="end" fill="#1D362D">Un petit rituel chaque soir</text></g>
<g font-family="A" font-size="38" font-weight="700"><path d="M92 850 H150" stroke="#E0A92B" stroke-width="10" stroke-linecap="round"/><text x="170" y="863" fill="#2B4238">Un exercice de temps en temps</text><text x="1125" y="863" text-anchor="end" font-weight="400" font-size="32" fill="#4A6459">Schéma simplifié</text></g></svg>"""
img = lambda n: "data:image/png;base64," + base64.b64encode(Path(f"/home/claude/vues/em/{n}.png").read_bytes()).decode()
fiches = CSS + f"""<div style="width:1200px;height:760px;background:#1D362D;position:relative;overflow:hidden">
<img src="{img('f3')}" style="position:absolute;width:470px;left:70px;top:90px;transform:rotate(-5deg)"><img src="{img('f8')}" style="position:absolute;width:470px;right:70px;top:90px;transform:rotate(5deg)"><img src="{img('f2')}" style="position:absolute;width:500px;left:350px;top:50px;box-shadow:0 0 0 6px #1D362D"></div>"""
with sync_playwright() as p:
    nav = p.chromium.launch(); g = nav.new_page(viewport={"width": 1200, "height": 1060})
    for nom, h in (("e3-cercle", cercle), ("e4-courbes", courbes), ("e5-fiches", fiches)):
        t = ICI / ".t.html"; t.write_text(h, encoding="utf-8"); g.goto(t.as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300)
        g.locator("svg,div").first.screenshot(path=str(ICI / f"{nom}.jpg"), type="jpeg", quality=88); t.unlink()
    nav.close()
