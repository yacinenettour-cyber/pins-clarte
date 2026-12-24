"""Construit le site statique Clarté Mentale dans site/_build/ (publié sur la branche gh-pages).

Usage : python3 site/outils/construire.py, puis site/outils/publier.sh pour mettre en ligne.
Dépendances : markdown, pillow.

Sources :
- contenu/site.json : réglages du site, guides gratuits, catégories, photo de chaque article ;
- contenu/articles/*.md : un article par fichier (en-tête entre --- puis Markdown) ;
- contenu/pages/*.md : pages fixes (à propos, mentions légales) ;
- contenu/style.css ; photos d'origine prises dans site/images/ ou, à défaut, dans fonds/ (redimensionnées ici en WebP).

Tout le HTML est écrit à la main ici (aucun thème ni service externe) : pages légères, données
structurées schema.org pour Google, et fichiers llms.txt / llms-full.txt pour les assistants IA.
"""
import datetime
import glob
import hashlib
import html
import inspect
import json
import os
import re
from urllib.parse import quote, urlsplit
import shutil
import subprocess
import sys
from xml.sax.saxutils import escape as xml_escape

import markdown
from markdown.extensions.toc import slugify_unicode
from PIL import Image, ImageOps, ImageStat

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SORTIE = os.path.join(RACINE, "_build")
DEPOT = os.path.dirname(RACINE)
SITE = json.load(open(os.path.join(RACINE, "contenu", "site.json"), encoding="utf-8"))
URL = SITE["url"].rstrip("/")
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]
SECTIONS_SPECIALES = {"l'essentiel", "questions fréquentes", "pour aller plus loin", "sources"}

ALT_OG_DEFAUT = "Clarté Mentale : un croissant de lune sur fond de nuit et la phrase « Ton système nerveux mérite une trêve. »"
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#0F1724" stroke="#8FBF9A" stroke-width="1.5"/>'
        '<path d="M20.5 8.5a8.5 8.5 0 1 0 3 12.6 7 7 0 1 1-3-12.6z" fill="#DFD5C6"/></svg>')


def date_fr(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MOIS[d.month - 1]} {d.year}"


def e(texte):
    return html.escape(texte or "", quote=True)


def etiqueter_cellules(table):
    """En-têtes de colonnes (scope="col") et de lignes : la première cellule de chaque ligne nomme la ligne
    (scope="row", RGAA 5.6 et 5.7). Chaque cellule reçoit aussi le titre de sa colonne (data-label) : sur mobile,
    le tableau s'affiche en fiches."""
    # Intitulés des colonnes sans les appels de source « [4] » (ils deviendraient des liens dans l'attribut).
    entetes = [re.sub(r"\s*\[[\d,\s–-]+\]", "", texte_brut(h)) for h in re.findall(r"<th[^>]*>(.*?)</th>", table, flags=re.S)]
    table = re.sub(r"<th(?=[\s>])(?![^>]*scope=)([^>]*)>", r'<th scope="col"\1>', table)
    corps = re.search(r"<tbody>.*?</tbody>", table, flags=re.S)
    if corps:
        lignes = re.sub(r"<tr>\s*<td([^>]*)>(.*?)</td>", r'<tr>\n<th scope="row"\1>\2</th>', corps.group(0), flags=re.S)
        table = table[:corps.start()] + lignes + table[corps.end():]
    def ligne(m):
        cellules = iter(entetes[1:])
        return re.sub(r"<td([^>]*)>", lambda c: f'<td{c.group(1)} data-label="{e(next(cellules, ""))}">', m.group(0))
    return re.sub(r"<tr>.*?</tr>", ligne, table, flags=re.S)


def md(texte):
    # Liste collée à la phrase qui l'annonce (sans ligne vide) : Markdown n'y voit qu'un paragraphe. On ajoute la ligne vide.
    texte = re.sub(r"(?m)^((?![ \t]*(?:[-*+] |\d+\. |\|)).*\S.*)\n(?=[ \t]*(?:[-*+] |\d+\. ))", r"\1\n\n", texte)
    rendu = markdown.markdown(texte, extensions=["extra", "sane_lists"], output_format="html")
    rendu = re.sub(r"<(ul|ol)>", r'<\1 class="liste">', rendu)  # listes du texte : un peu d'air entre les points
    rendu = re.sub(r"<table>.*?</table>", lambda m: etiqueter_cellules(m.group(0)), rendu, flags=re.S)
    # En-tête de première colonne vide (« | | A | B | ») : intitulé lu par les lecteurs d'écran seulement.
    rendu = re.sub(r"<th([^>]*)>\s*</th>", r'<th\1><span class="lecteur-ecran">Critère</span></th>', rendu)
    return rendu.replace("<table>", '<div class="tableau"><table>').replace("</table>", "</table></div>")


def texte_brut(html_txt):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", html_txt))).strip()


# ---------------------------------------------------------------- lecture des articles

def lire_entete(chemin):
    brut = open(chemin, encoding="utf-8").read().replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n(.*)", brut, re.S)
    if not m:
        sys.exit(f"En-tête manquant : {chemin}")
    entete = {}
    for ligne in m.group(1).split("\n"):
        if ":" in ligne:
            cle, val = ligne.split(":", 1)
            entete[cle.strip()] = val.strip()
    return entete, m.group(2).strip()


def decouper_sections(corps):
    """Renvoie [(titre H2 ou None, texte)] dans l'ordre."""
    morceaux = re.split(r"^## +(.+?)\s*$", corps, flags=re.M)
    sections = [(None, morceaux[0].strip())] if morceaux[0].strip() else []
    for i in range(1, len(morceaux), 2):
        sections.append((morceaux[i].strip(), morceaux[i + 1].strip()))
    return sections


def appels_de_source(html_txt, nb_sources):
    """[1] ou [1, 3] dans le texte -> exposants cliquables vers la liste des sources."""
    def remplacer(m):
        nums = [int(n) for n in re.findall(r"\d+", m.group(1))]
        if not nums or max(nums) > nb_sources:
            return m.group(0)
        liens = ", ".join(f'<a href="#source-{n}" aria-label="Source {n}">{n}</a>' for n in nums)
        return f"<sup>[{liens}]</sup>"
    return re.sub(r"\[(\d+(?:\s*[,;]\s*\d+)*)\](?!\()", remplacer, html_txt)


# Type de chaque source, affiché sous l'article (E-E-A-T) : (fin du domaine, famille, libellé).
TYPES_SOURCES = [
    ("inserm.fr", "officiel", "Inserm, institut public de recherche médicale"),
    ("has-sante.fr", "officiel", "Haute Autorité de santé"),
    ("ameli.fr", "officiel", "Assurance maladie"),
    ("sante.fr", "officiel", "Santé.fr, service public d'information en santé"),
    ("inrs.fr", "officiel", "INRS, prévention des risques professionnels"),
    ("who.int", "officiel", "Organisation mondiale de la santé"),
    ("service-public.gouv.fr", "officiel", "Service-Public.fr, site officiel de l'administration"),
    ("3114.fr", "officiel", "Numéro national de prévention du suicide"),
    ("mangerbouger.fr", "officiel", "Manger Bouger, Programme national nutrition santé"),
    ("efsa.europa.eu", "officiel", "Autorité européenne de sécurité des aliments"),
    ("ods.od.nih.gov", "officiel", "Instituts nationaux de la santé des États-Unis (NIH)"),
    ("nhs.uk", "officiel", "NHS, service de santé publique britannique"),
    ("nhsinform.scot", "officiel", "NHS Inform, service d'information en santé de l'Écosse"),
    ("santepubliquefrance.fr", "officiel", "Santé publique France, agence nationale de santé publique"),
    ("nice.org.uk", "officiel", "NICE, institut national britannique pour l'excellence en santé"),
    ("anses.fr", "officiel", "Anses, agence publique de sécurité sanitaire"),
    ("cdc.gov", "officiel", "CDC, agence américaine de santé publique"),
    ("travail-emploi.gouv.fr", "officiel", "Ministère du Travail"),
    ("securite-routiere.gouv.fr", "officiel", "Sécurité routière, site officiel"),
    ("service-public.fr", "officiel", "Service Public, site officiel de l’administration"),
    ("reseau-morphee.fr", "documentation", "Réseau Morphée, ressource sur le sommeil"),
    ("endocrine.org", "reference", "Endocrine Society, société savante"),
    ("vidal.fr", "information", "Vidal, site d’information sur les médicaments"),
    ("alcool-info-service.fr", "officiel", "Alcool Info Service, service public d'aide à distance (Santé publique France)"),
    ("sports.gouv.fr", "officiel", "Ministère des Sports"),
    ("mind.org.uk", "information", "Mind, association britannique de santé mentale"),
    ("institut-sommeil-vigilance.org", "reference", "Institut national du sommeil et de la vigilance"),
    ("msdmanuals.com", "reference", "Manuel médical de référence"),
    ("clevelandclinic.org", "reference", "Cleveland Clinic, centre médical américain"),
    ("urmc.rochester.edu", "reference", "Centre médical de l'Université de Rochester"),
    ("phqscreeners.com", "reference", "Manuel officiel du questionnaire"),
    ("umontreal.ca", "reference", "Université de Montréal"),
    ("cmu.edu", "reference", "Université Carnegie Mellon"),
    ("sleepfoundation.org", "information", "Site d'information spécialisé"),
    ("sos-amitie.com", "association", "Association d'écoute"),
    ("suicide-ecoute.fr", "association", "Association de prévention du suicide"),
    ("filsantejeunes.com", "association", "Service d'écoute pour les 12-25 ans"),
    ("nightline.fr", "association", "Association d'écoute pour les étudiants"),
]
FAMILLES_SOURCES = {"officiel": ("source officielle", "sources officielles"),
                    "reference": ("référence médicale", "références médicales"),
                    "etude": ("publication scientifique", "publications scientifiques"),
                    "information": ("site d'information", "sites d'information"),
                    "association": ("association d'écoute", "associations d'écoute"),
                    "documentation": ("ressource documentaire", "ressources documentaires")}


# Dépôts et éditeurs reconnus : on ne classe que leurs chemins de publications.
# Ajouter les autres sources au cas par cas, sans présumer leur nature à partir d'une URL inconnue.
CHEMINS_PUBLICATIONS = {
    "pubmed.ncbi.nlm.nih.gov": r"^/\d+",
    "pmc.ncbi.nlm.nih.gov": r"^/articles/PMC\d+",
    "europepmc.org": r"^/article/(?:MED|PMC)/",
    "doi.org": r"^/10\.\d+/",
    "bmcpsychiatry.biomedcentral.com": r"^/articles/10\.",
    "link.springer.com": r"^/article/10\.",
    "www.frontiersin.org": r"^/journals/[^/]+/articles/10\.",
    "boris.unibe.ch": r"^/58304/?$",
    "inequality.hks.harvard.edu": r"^/publications/cognitive-dimension-household-labor/?$",
    "research-portal.uu.nl": r"^/en/publications/",
    "shs.hal.science": r"^/halshs-01503920v1",
}


def type_source(url):
    adresse = urlsplit(url)
    hote = (adresse.hostname or "").rstrip(".").lower()
    for domaine, famille, libelle in TYPES_SOURCES:
        if hote == domaine or hote.endswith("." + domaine):
            return famille, libelle
    chemin = CHEMINS_PUBLICATIONS.get(hote)
    if chemin and re.match(chemin, adresse.path):
        return "etude", "Publication scientifique"
    return "documentation", "Ressource documentaire"


def bilan_sources(sources):
    """« 8 sources : 3 organismes officiels de santé, 1 référence médicale, 4 études scientifiques »."""
    comptes = {}
    for _, u in sources:
        famille = type_source(u)[0]
        comptes[famille] = comptes.get(famille, 0) + 1
    morceaux = [f"{n} {FAMILLES_SOURCES[f][0 if n == 1 else 1]}" for f in FAMILLES_SOURCES for n in [comptes.get(f, 0)] if n]
    return f"{len(sources)} sources : " + ", ".join(morceaux)


def lire_article(chemin):
    entete, corps = lire_entete(chemin)
    slug = entete["slug"]
    sections = decouper_sections(corps)
    resume, intro, faq, suite, sources, corps_md = [], "", [], "", [], []
    for titre, texte in sections:
        cle = (titre or "").lower().replace("’", "'")
        if cle == "l'essentiel":
            lignes = texte.split("\n")
            puces = [l[2:].strip() for l in lignes if l.startswith("- ")]
            reste = "\n".join(l for l in lignes if not l.startswith("- ")).strip()
            resume, intro = puces, reste
        elif cle == "questions fréquentes":
            for q, r in re.findall(r"^### +(.+?)\s*\n(.*?)(?=^### |\Z)", texte, flags=re.M | re.S):
                faq.append((q.strip(), r.strip()))
        elif cle == "pour aller plus loin":
            suite = texte
        elif cle == "sources":
            # L'adresse peut contenir des parenthèses équilibrées (DOI du type S0006-3223(03)00465-7).
            for titre_s, url_s in re.findall(r"^\s*\d+\.\s*\[(.+?)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", texte, flags=re.M):
                sources.append((titre_s.strip(), url_s.strip()))
        elif titre is None:
            intro = (intro + "\n\n" + texte).strip()
        else:
            corps_md.append(f"## {titre}\n\n{texte}")
    reglages = SITE["articles"].get(slug, {})
    texte_compte = " ".join([intro, "\n".join(corps_md), suite, " ".join(resume)] + [q + " " + r for q, r in faq])
    mots = len(re.findall(r"\w+", texte_compte))
    return {
        "slug": slug, "titre": entete["titre"], "titre_seo": entete.get("titre_seo") or entete["titre"],
        "description": entete["description"], "mot_cle": entete.get("mot_cle", ""),
        "guide": entete.get("guide", "aucun"), "resume": resume, "intro": intro, "faq": faq,
        "suite": suite, "sources": sources, "corps_md": "\n\n".join(corps_md),
        "categorie": reglages.get("categorie", "stress"), "image": reglages.get("image", ""),
        "credit": reglages.get("credit", ""), "alt": reglages.get("alt", entete.get("image", "")),
        "date": entete.get("date", SITE["date_publication"]),
        "maj": entete.get("maj", entete.get("date", SITE["date_publication"])),
        "mots": mots, "lecture": max(1, round(mots / 220)),
    }


# ---------------------------------------------------------------- images

def preparer_image(nom, base=None):
    """<nom> -> img/<base>-1200.webp, -640.webp, og-<base>.jpg (1200x630) et <base>-1x1/4x3/16x9.jpg.
    <base> : adresse de l'article, pour des noms de fichiers descriptifs (référencement des images)."""
    if not nom:
        return None
    source = os.path.join(RACINE, "images", nom)
    if not os.path.exists(source):
        source = os.path.join(DEPOT, "fonds", nom)
    base = base or os.path.splitext(nom)[0]
    dossier = os.path.join(SORTIE, "img")
    os.makedirs(dossier, exist_ok=True)
    img = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
    sorties = {}
    for largeur in (1200, 640):
        l = min(largeur, img.width)
        h = round(img.height * l / img.width)
        # Bandeau 3:2 centré sur le tiers haut (visages) pour l'article et les cartes.
        cible_h = round(l * 2 / 3)
        red = img.resize((l, h), Image.LANCZOS)
        if h > cible_h:
            haut = max(0, min(h - cible_h, round(h * 0.18)))
            red = red.crop((0, haut, l, haut + cible_h))
        chemin = os.path.join(dossier, f"{base}-{largeur}.webp")
        red.save(chemin, "WEBP", quality=78, method=6)
        sorties[largeur] = (f"/img/{base}-{largeur}.webp", red.width, red.height)
    # Photo déjà très sombre (luminosité moyenne < 50/255) : pas de teinte commune, elle la noircirait.
    sorties["sombre"] = ImageStat.Stat(img.convert("L")).mean[0] < 50
    og = ImageOps.fit(img, (1200, 630), Image.LANCZOS, centering=(0.5, 0.3))
    og.save(os.path.join(dossier, f"og-{base}.jpg"), "JPEG", quality=82, optimize=True)
    sorties["og"] = f"/img/og-{base}.jpg"
    # Formats recommandés par Google pour l'image d'un article (16:9, 4:3, 1:1), au moins 1200 px de large.
    sorties["formats"] = []
    for nom_format, taille in (("16x9", (1200, 675)), ("4x3", (1200, 900)), ("1x1", (1200, 1200))):
        ImageOps.fit(img, taille, Image.LANCZOS, centering=(0.5, 0.3)).save(
            os.path.join(dossier, f"{base}-{nom_format}.jpg"), "JPEG", quality=80, optimize=True, progressive=True)
        sorties["formats"].append(f"/img/{base}-{nom_format}.jpg")
    return sorties


def image_epingle(a):
    """Image verticale 1000x1500 au format épingle : photo en haut, titre dans un bandeau sombre en dessous
    (le texte ne recouvre jamais la photo). Sert au bouton « Enregistrer sur Pinterest » de l'article."""
    from PIL import ImageDraw, ImageFont
    if not a.get("image"):
        return None
    source = os.path.join(RACINE, "images", a["image"])
    if not os.path.exists(source):
        source = os.path.join(DEPOT, "fonds", a["image"])
    W, H, H_PHOTO = 1000, 1500, 860
    toile = Image.new("RGB", (W, H), "#0F1724")
    photo = ImageOps.fit(ImageOps.exif_transpose(Image.open(source)).convert("RGB"), (W, H_PHOTO), Image.LANCZOS, centering=(0.5, 0.35))
    if not a["images"].get("sombre"):
        # Même teinte douce que sur le site.
        photo = Image.blend(photo, Image.new("RGB", photo.size, "#3A5F43"), 0.10)
    toile.paste(photo, (0, 0))
    d = ImageDraw.Draw(toile)
    d.rectangle((0, H_PHOTO, W, H_PHOTO + 8), fill="#8FBF9A")
    marge, haut, bas = 70, H_PHOTO + 70, H - 150
    def couper(texte, police, largeur):
        lignes, ligne = [], ""
        for mot in texte.split():
            essai = (ligne + " " + mot).strip()
            if d.textlength(essai, font=police) <= largeur:
                ligne = essai
            else:
                lignes.append(ligne); ligne = mot
        return lignes + [ligne]
    titre = a["titre_seo"]
    for taille in range(72, 38, -2):
        police = ImageFont.truetype(os.path.join(DEPOT, "Poppins-Bold.ttf"), taille)
        lignes = couper(titre, police, W - 2 * marge)
        hauteur_ligne = int(taille * 1.22)
        if len(lignes) * hauteur_ligne <= bas - haut:
            break
    y = haut
    for ligne in lignes:
        d.text((marge, y), ligne, font=police, fill="#DFD5C6"); y += hauteur_ligne
    petite = ImageFont.truetype(os.path.join(DEPOT, "Poppins-Regular.ttf"), 30)
    d.text((marge, H - 100), "Clarté Mentale · contactapaisement-mental.fr", font=petite, fill="#8FBF9A")
    chemin = os.path.join(SORTIE, "img", f"epingle-{a['slug']}.jpg")
    toile.save(chemin, "JPEG", quality=86, optimize=True)
    return f"/img/epingle-{a['slug']}.jpg"


def miniature_epingle(chemin):
    """Miniature WebP de l'image à épingler (affichée à ~100 px ; audit du 13/10/2026 : 158 à 300 Ko économisés).
    L'image complète reste celle envoyée à Pinterest."""
    source = os.path.join(SORTIE, chemin.lstrip("/"))
    mini = os.path.splitext(chemin)[0] + "-mini.webp"
    cible = os.path.join(SORTIE, mini.lstrip("/"))
    if not os.path.exists(source):
        return chemin
    if not os.path.exists(cible) or os.path.getmtime(cible) < os.path.getmtime(source):
        Image.open(source).convert("RGB").resize((240, 360), Image.LANCZOS).save(cible, "WEBP", quality=80)
    return mini


def bloc_epingle(a):
    """Bouton « Enregistrer sur Pinterest » : simple lien vers Pinterest, sans script ni cookie sur le site."""
    if not a.get("epingle"):
        return ""
    lien = ("https://www.pinterest.com/pin/create/button/?url=" + quote(f"{URL}/{a['slug']}/", safe="")
            + "&media=" + quote(URL + a["epingle"], safe="") + "&description=" + quote(f"{a['titre']} — {a['description']}"[:480], safe=""))
    return f"""<aside class="epingle" id="enregistrer" aria-label="Enregistrer sur Pinterest">
<img src="{miniature_epingle(a['epingle'])}" width="1000" height="1500" alt="{e(a['titre_seo'])} : fiche à enregistrer sur Pinterest" loading="lazy" decoding="async">
<div>
<p class="type">À garder pour plus tard</p>
<p>Enregistre cet article sur Pinterest pour le retrouver le soir où tu en auras besoin.</p>
<a class="bouton-pinterest" href="{lien}" target="_blank" rel="noopener">Enregistrer sur Pinterest<span class="lecteur-ecran"> (nouvelle fenêtre)</span></a>
</div>
</aside>"""


# ---------------------------------------------------------------- gabarits

# Menu mobile commun à toutes les pages (accueil compris) : même en-tête partout sur mobile, rien ne bouge d'une page à l'autre.
MENU_CSS = open(os.path.join(RACINE, "contenu", "menu.css"), encoding="utf-8").read().strip()
MENU_JS = open(os.path.join(RACINE, "contenu", "menu.js"), encoding="utf-8").read().strip()
def compiler_theme(css):
    """theme.css : « @clair » -> choix « clair » fait avec le bouton, ou appareil réglé en clair (sauf choix « sombre »)."""
    clair = css.replace("@clair ", ':root[data-theme="clair"] ')
    systeme = css.split("*/", 1)[1].replace("@clair ", ':root:not([data-theme="sombre"]) ')
    return clair.strip() + "\n@media (prefers-color-scheme: light) {\n" + systeme.strip() + "\n}"


THEME_CSS = compiler_theme(open(os.path.join(RACINE, "contenu", "theme.css"), encoding="utf-8").read())
# Avant tout affichage : thème choisi sur cet appareil (sinon celui de l'appareil) et classe « js » (bouton du thème).
THEME_TETE = ('<script>(function(){var r=document.documentElement;r.classList.add("js");try{var t=localStorage.getItem("cm-theme");'
              'if(t==="clair"||t==="sombre")r.dataset.theme=t}catch(e){}})();</script>')
THEME_BOUTON = ('<button class="theme-bascule" type="button" aria-label="Passer en mode clair" title="Passer en mode clair">'
                '<svg class="soleil" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4'
                'M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
                '<svg class="lune" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg></button>')
CSS_SITE = (open(os.path.join(RACINE, "contenu", "style.css"), encoding="utf-8").read().rstrip() + "\n\n" + MENU_CSS + "\n\n"
            + THEME_CSS + "\n")
# Version dans l'adresse de la feuille de style : après une mise en ligne, jamais de page neuve avec l'ancien style en cache.
VERSION_CSS = hashlib.sha1(CSS_SITE.encode("utf-8")).hexdigest()[:8]
# Menus communs à toutes les pages, accueil compris (mêmes liens, même ordre : RGAA 12.2) ; le guide n'y figure
# qu'une fois, en bouton. Sans JavaScript, le bouton menu est remplacé par un lien vers la navigation du pied de page.
NAV_PRINCIPALE = [("/test-stress-anxiete/", "Le test"), ("/articles/", "Articles"), ("/exercices-respiration/", "Respiration"),
                  ("/la-formation/", "La formation"), ("/a-propos/", "À propos")]
MENU_MOBILE = [("/", "Accueil")] + NAV_PRINCIPALE + [("/recherche/", "Rechercher")]
MENU_SANS_JS = '<a class="menu-sans-js" href="#navigation-pied">Menu</a>'
# Une seule offre sur tout le site (consigne de l'utilisateur du 10/10/2026 : jamais le choix entre le plan, le guide et
# la formation au même endroit ; l'e-mail d'abord, le reste par e-mail). Le guide sommeil est le seul produit gratuit
# relié à une séquence d'e-mails (guide envoyé tout de suite, conseils, puis présentation de la formation).
OFFRE = "sommeil"
# Quand le sujet de la page n'est pas le sommeil, on fait le pont vers le guide (il parle des soirs où le mental tourne).
PONTS = {"stress": "Si ce stress te suit jusqu'au lit", "mental": "Si la charge mentale te suit jusqu'au lit"}
SUITE_EMAIL = ("Tu le reçois tout de suite par e-mail, puis quelques conseils pour tes soirées et la présentation du "
               "programme complet, si tu veux aller plus loin. Désinscription en un clic.")
SOURCES_JS = open(os.path.join(RACINE, "contenu", "sources.js"), encoding="utf-8").read().strip()


def lien_guide_menu(contenu, medium="menu", campagne="site"):
    """Adresse d'inscription au guide depuis les menus (suivi par emplacement dans systeme.io)."""
    return (f"{SITE['guides'][OFFRE]['url']}?utm_source=site&utm_medium={medium}&utm_campaign={campagne}"
            f"&utm_content={contenu}")


# Rappel d'urgence en bas de chaque article et page santé (numéros vérifiés sur Service-Public.fr et 3114.fr).
URGENCE_HTML = ('<p class="urgence">Urgence : <a href="tel:15">15</a> ou <a href="tel:112">112</a> '
                '(<a href="sms:114">114</a> par SMS pour les personnes sourdes ou malentendantes). Pensées suicidaires : '
                '<a href="tel:3114">3114</a>, gratuit, 24 h/24. <a href="/ressources-urgence/">Toutes les ressources d\'urgence et '
                'lignes d\'écoute</a></p>')


def balise_google(chemin):
    code = SITE.get("mesure", {}).get("google_verification")
    return f'<meta name="google-site-verification" content="{e(code)}">' if code and chemin == "/" else ""


def balise_mesure():
    """Cloudflare Web Analytics : mesure d'audience sans cookie, active seulement si un jeton est renseigné."""
    jeton = SITE.get("mesure", {}).get("cloudflare_jeton")
    if not jeton:
        return ""
    # Script de Cloudflare (type module, réglage dans data-cf-beacon, qu'il retrouve dans la page) chargé seulement
    # si l'appareil n'a pas été marqué « ne pas compter » : l'éditeur ouvre une fois /?compter=non sur ses appareils
    # pour que ses propres visites ne faussent pas les chiffres (/?compter=oui pour annuler). Cloudflare ne sait pas
    # exclure le propriétaire du site lui-même.
    script = """(function(){var cle="cm-ne-pas-compter",m=/[?&]compter=(oui|non)\\b/.exec(location.search),moi=false;
try{if(m){if(m[1]==="non")localStorage.setItem(cle,"1");else localStorage.removeItem(cle);}moi=localStorage.getItem(cle)==="1";}catch(e){}
if(m){var d=document.createElement("div");d.setAttribute("role","status");d.textContent=moi?"Tes visites ne sont plus comptées sur cet appareil.":"Tes visites sont de nouveau comptées sur cet appareil.";
d.style.cssText="position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:99;max-width:90vw;padding:12px 18px;border-radius:12px;background:#DFD5C6;color:#0F1724;font:600 15px/1.4 system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.4)";
document.body.appendChild(d);setTimeout(function(){d.remove();},6000);}
if(moi)return;var s=document.createElement("script");s.type="module";s.src="https://static.cloudflareinsights.com/beacon.min.js";
s.setAttribute("data-cf-beacon",@CONFIG@);document.body.appendChild(s);})();"""
    return "<script>" + script.replace("@CONFIG@", json.dumps(json.dumps({"token": jeton}))) + "</script>"


def balise_ga4(chemin):
    """Charge localement la CMP ; aucune transmission Google avant le consentement."""
    if chemin in {"/journal-humeur/", "/test-stress-anxiete/", "/recherche/", "/ressources-urgence/", "/404.html"}:
        return ""
    return '<script src="/mesure-ga4.js" defer></script>'


def theme_de(a):
    return SITE.get("themes", {}).get(a["categorie"])


def insecables(contenu):
    """Typographie française : espace insécable avant « : ; ? ! % », entre un nombre et son unité et à l'intérieur
    des guillemets, dans le texte seulement (ni les balises, ni les scripts, ni les styles), pour éviter un « : »
    ou un « g » seul en début de ligne."""
    def texte(m):
        t = re.sub(r" ([:;?!»%])", "\u00a0\\1", m.group(1))
        t = re.sub(r"(\d) (?=(?:g|mg|kg|ml|h|min)\b|€)", "\\1\u00a0", t)
        # Audit du 13/10/2026 : « GAD-7 », « 4-6 », « 4-7-8 » jamais coupés au trait d'union en fin de ligne.
        t = re.sub(r"(?<![\w-])(GAD-7|4-7-8|4-6|5-5)(?![\w-])", r'<span class="insec">\1</span>', t)
        return ">" + t.replace("« ", "«\u00a0") + "<"
    morceaux = re.split(r"(<script.*?</script>|<style.*?</style>)", contenu, flags=re.S)
    return "".join(m if i % 2 else re.sub(r">([^<]+)<", texte, m) for i, m in enumerate(morceaux))


def pied(base="", conteneur="large"):
    """Pied de page commun (accueil et autres pages) : trois colonnes de liens, puis le rappel des numéros d'urgence."""
    colonnes = [
        ("pied-lire", "Lire", [("/articles/", "Tous les articles")]
         + [(f'/{th["slug"]}/', th["nom"]) for th in SITE.get("themes", {}).values()]
         + [("/videos/", "Vidéos"), ("/questions-frequentes/", "Questions fréquentes"), ("/glossaire/", "Glossaire")]),
        ("pied-outils", "Outils gratuits", [
            ("/test-stress-anxiete/", "Test stress et anxiété"), ("/respiration-guidee/", "Respiration guidée"),
            ("/exercices-respiration/", "Exercices de respiration"), ("/fiche-respiration/", "Fiche respiration à imprimer"),
            ("/journal-humeur/", "Journal d'humeur"), ("/ressources-libres/", "Ressources à réutiliser"),
            ("/guides-gratuits/", "Guide gratuit"), ("/recherche/", "Rechercher")]),
        ("pied-site", "Le site", [
            ("/a-propos/", "À propos"), ("/methode-editoriale/", "Méthode éditoriale"), ("/la-formation/", "La formation"),
            ("/mentions-legales/", "Mentions légales et confidentialité"), ("/accessibilite/", "Accessibilité : partiellement conforme"),
            (SITE["pinterest"], "Pinterest"), (SITE["youtube"], "YouTube")]),
    ]
    def lien(href, texte):
        if href.startswith("http"):
            return f'<a href="{href}" rel="me">{e(texte)}</a>'
        # Mot composé (« burn-out ») jamais coupé au trait d'union
        texte = re.sub(r"(\w+-\w+)", r'<span class="mot">\1</span>', e(texte))
        return f'<a href="{base}{href}">{texte}</a>'
    blocs = "".join(f'<div><h2 class="pied-titre" id="{ident}">{titre}</h2><ul aria-labelledby="{ident}">'
                    + "".join(f"<li>{lien(h, t)}</li>" for h, t in liens) + "</ul></div>"
                    for ident, titre, liens in colonnes)
    return insecables(f"""<footer class="pied"><div class="{conteneur}">
<nav class="pied-colonnes" id="navigation-pied" aria-label="Liens du pied de page">{blocs}</nav>
<p class="pied-urgence">Les contenus de ce site sont des informations de bien-être : ils ne remplacent pas l'avis d'un médecin ou d'un psychologue. En cas d'urgence, appelle le <a href="tel:15">15</a> ou le <a href="tel:112">112</a> ; en cas de pensées suicidaires, le <a href="tel:3114">3114</a> (gratuit, 24 h/24). <a href="{base}/ressources-urgence/">Toutes les ressources d'urgence</a></p>
<p class="pied-bas">© <span id="annee">{datetime.date.today().year}</span> {e(SITE['nom'])}</p>
</div></footer>""")


def page(titre, description, chemin, contenu, schemas=(), image_og=None, type_og="website", nav="", meta_article=None, tete="",
         image_alt=None, sans_guide=False):
    """sans_guide : pas de bouton du guide dans l'en-tête ni le menu (page formation, articles « guide: aucun »)."""
    contenu = insecables(contenu)
    guide_entete = "" if sans_guide else f'<li><a class="bouton bouton-entete" href="{e(lien_guide_menu("entete"))}">Guide gratuit</a></li>'
    guide_menu = "" if sans_guide else f'\n<li><a class="bouton" href="{e(lien_guide_menu("menu-mobile"))}" tabindex="-1">Recevoir le guide gratuit</a></li>' 
    canon = URL + chemin
    image_og = URL + (image_og or "/img/og-defaut.jpg")
    verif = SITE.get("pinterest_verification")
    blocs_ld = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False, separators=(",", ":"))}</script>'
        for s in schemas)
    def lien_nav(href, texte):
        courant = ' aria-current="page"' if href in (nav, chemin) else ""
        return f'<a href="{href}"{courant}>{texte}</a>'
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
{THEME_TETE}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{e(SITE['nom'])}">
<meta property="og:type" content="{type_og}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{image_og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(image_alt or ALT_OG_DEFAUT)}">
<meta name="twitter:card" content="summary_large_image">
{meta_article or ""}
{f'<meta name="p:domain_verify" content="{verif}">' if verif and chemin == "/" else ""}
{balise_google(chemin)}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{e(SITE['nom'])}" href="/feed.xml">
<meta name="theme-color" content="#0F1724">
<link rel="preload" href="/polices/syne.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/polices/plus-jakarta-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={VERSION_CSS}">
{tete}
{blocs_ld}
</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header class="entete"><div class="large">
<a class="marque" href="/">{LOGO}{e(SITE['nom'])}</a>
<nav class="nav" aria-label="Menu principal"><ul>{"".join(f"<li>{lien_nav(h, t)}</li>" for h, t in NAV_PRINCIPALE)}{guide_entete}</ul></nav>
<div class="actions-entete">{THEME_BOUTON}{MENU_SANS_JS}<button class="burger" id="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu-mobile"><span></span><span></span><span></span></button></div>
</div></header>
<nav class="menu-mobile" id="menu-mobile" aria-label="Menu mobile" aria-hidden="true">
<ul>{"".join(f'<li><a href="{h}" tabindex="-1"' + (' aria-current="page"' if h == chemin else "") + f'>{t}</a></li>' for h, t in MENU_MOBILE)}{guide_menu}</ul>
</nav>
<main id="contenu">
{contenu}
</main>
{pied()}
<script>
{MENU_JS}
</script>
{f"<script>{chr(10)}{SOURCES_JS}{chr(10)}</script>" if 'class="repli-sources"' in contenu else ""}
{balise_mesure()}
{balise_ga4(chemin)}
</body>
</html>
"""


def carte_guide(cle, article=None, titre_niveau="h2", pont=""):
    g = SITE["guides"][cle]
    accroche = f"{pont} et que le mental s'emballe au moment de dormir, ce guide est fait pour ces soirs-là." if pont else g["accroche"]
    utm = f"utm_source=site&utm_medium={'article' if article else 'page'}&utm_campaign={article or 'site'}"
    if article:
        utm += "&utm_content=fin"
    points = "".join(f"<li>{e(p)}</li>" for p in g["points"])
    return f"""<aside class="guide" aria-label="{e(g['type'])}">
<div class="livret" aria-hidden="true">{e(g['titre'])}<span>{e(SITE['nom'])}</span></div>
<div>
<p class="type">{e(g['type'])}</p>
<{titre_niveau}>{e(g['titre'])}</{titre_niveau}>
<p>{e(accroche)}</p>
<ul>{points}</ul>
<a class="bouton" href="{g['url']}?{utm}">{e(g['bouton'])}</a>
<small>Gratuit. {e(SUITE_EMAIL)} Repères de bien-être, pas un avis médical.</small>
</div>
</aside>"""


def rappel_guide(cle, slug, pont=""):
    """Rappel discret du guide gratuit au milieu d'un article (beaucoup de lecteurs n'arrivent pas à la fin)."""
    g = SITE["guides"][cle]
    texte = f"{pont} : {g['rappel'].split(' : ', 1)[1]}" if pont and " : " in g["rappel"] else g["rappel"]
    lien = f"{g['url']}?utm_source=site&utm_medium=article&utm_campaign={slug}&utm_content=milieu"
    return f"""<aside class="rappel-guide" aria-label="Rappel : {e(g['type'].lower())}">
<p><span class="type">{e(g['type'])}</span><strong>{e(g['titre'])}</strong> · {e(texte)}</p>
<a href="{lien}">{e(g['bouton'])} <span aria-hidden="true">→</span></a>
</aside>"""


def teinte(img, a):
    """Enveloppe une photo d'article : teinte commune (verte et sourde) pour l'accorder aux couleurs du site."""
    sombre = " sombre" if a.get("images", {}).get("sombre") else ""
    return f'<span class="teinte{sombre}">{img}</span>'


def carte_article(a, niveau="h3"):
    img = ""
    if a.get("images"):
        src, l, h = a["images"][640]
        img = teinte(f'<img src="{src}" width="{l}" height="{h}" alt="" loading="lazy" decoding="async">', a)
    return f"""<article class="carte">{img}<div class="corps">
<p class="cat">{e(SITE["categories"][a["categorie"]])}</p>
<{niveau}><a href="/{a['slug']}/">{e(a['titre'])}</a></{niveau}>
<p class="resume">{e(a['description'])}</p>
<p class="carte-meta">{a['lecture']} min de lecture</p>
</div></article>"""


def grille(articles):
    """Cartes d'articles en liste (RGAA 9.3 : des éléments présentés visuellement en liste sont balisés en liste)."""
    return '<ul class="grille" role="list">' + "".join(f"<li>{carte_article(a)}</li>" for a in articles) + "</ul>"


def ariane(elements):
    lis = "".join(
        f'<li><a href="{href}">{e(nom)}</a></li>' if href else (f'<li aria-current="page" class="long">{e(nom)}</li>' if len(nom) > 30 else f'<li aria-current="page">{e(nom)}</li>')
        for nom, href in elements)
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": nom, **({"item": URL + href} if href else {})}
        for i, (nom, href) in enumerate(elements)]}
    return f'<nav class="ariane" aria-label="Fil d\'Ariane"><ol>{lis}</ol></nav>', schema


def relecture_html(entete):
    """Page relue par un professionnel de santé (champs relu_par, relu_profession, relu_lien, relu_le du front matter) :
    la mention remplace « pas encore relue » (méthode éditoriale : nom, profession et date de relecture affichés)."""
    if not entete.get("relu_par"):
        return ""
    return ("<strong>Qui écrit ?</strong> " + SITE["auteur"]["nom"] + ", " + SITE["auteur"]["metier"]
            + ". <strong>Page relue par</strong> <a href=\"" + e(entete["relu_lien"]) + "\">" + e(entete["relu_par"]) + "</a>, "
            + e(entete["relu_profession"]) + ", le " + date_fr(entete["relu_le"]) + ". Chaque affirmation renvoie à sa source "
            "(voir la <a href=\"/methode-editoriale/\">méthode éditoriale</a>).")


# Qui écrit, rappelé sur chaque article (audit du 13/10/2026 : sujet santé, le lecteur doit le savoir sur la page lue).
AUTEUR_HTML = ("<strong>Qui écrit ?</strong> " + SITE["auteur"]["nom"] + ", " + SITE["auteur"]["metier"]
               + ". Cet article n'a pas encore été relu par un professionnel de santé : "
               "chaque affirmation renvoie à sa source (voir la <a href=\"/methode-editoriale/\">méthode éditoriale</a>).")


def editeur():
    return {"@type": "Organization", "@id": URL + "/#organisation", "name": SITE["nom"], "url": URL + "/",
            "logo": {"@type": "ImageObject", "url": URL + "/logo.png", "width": 512, "height": 512},
            "sameAs": [SITE["pinterest"], SITE["youtube"]], "publishingPrinciples": URL + "/methode-editoriale/"}


def auteur():
    personne = {"@type": "Person", "@id": URL + "/a-propos/#auteur", "name": SITE["auteur"]["nom"],
                "jobTitle": SITE["auteur"]["role"], "description": SITE["auteur"]["description"],
                "url": URL + SITE["auteur"]["page"],
                "worksFor": {"@id": URL + "/#organisation"}}
    if SITE["auteur"].get("photo"):
        personne["image"] = URL + SITE["auteur"]["photo"]
    return personne


def avatar(taille, classe):
    photo = SITE["auteur"].get("photo")
    if not photo:
        return ""
    alt = "" if classe == "avatar" else e(SITE["auteur"].get("photo_alt", SITE["auteur"]["nom"]))
    return f'<img class="{classe}" src="{photo}" width="{taille}" height="{taille}" alt="{alt}">'


# Titres de sources en anglais (RGAA 8.7 : changement de langue indiqué) : repérés par leurs mots les plus courants,
# plus quelques titres trop courts pour être reconnus. Les noms propres (revues, organismes) ne sont pas concernés.
MOTS_ANGLAIS = set("the of and in on for with to a an from by is are or at its their after during between effects effect "
                   "study trial review randomized among adults sleep stress anxiety how what does do be can not more less "
                   "than vs versus into over".split())
MOTS_FRANCAIS = set("le la les des du de et en un une pour sur dans au aux par est sont ou avec sans que qui ce ces son "
                    "sa ses leur".split())
TITRES_ANGLAIS = {"Scales", "Moon Face: Causes & Treatment", "Magnesium", "Revenge Bedtime Procrastination"}


def titre_source_html(texte):
    """Titre d'une source (avant « — »), balisé lang="en" s'il est en anglais ; la suite (éditeur, auteurs, année) reste telle quelle."""
    titre, sep, reste = texte.partition(" — ")
    mots = re.findall(r"[a-zàâçéèêëîïôûùüÿœ']+", titre.lower())
    anglais = titre in TITRES_ANGLAIS or (sum(m in MOTS_ANGLAIS for m in mots) > sum(m in MOTS_FRANCAIS for m in mots)
                                           and not re.search(r"[àâçéèêëîïôûùüœ]", titre.lower()))
    return (f'<span lang="en">{e(titre)}</span>' if anglais else e(titre)) + e(sep + reste)


def liste_sources(sources, objet="l'article"):
    """Sources repliées (consigne du 10/10/2026) : une ligne en bas de page, la liste complète au toucher ; les liens
    [1] du texte et « 8 sources » en haut ouvrent la liste (sources.js). Le contenu reste dans la page (moteurs, IA)."""
    return ('<section class="sources" id="sources"><details class="repli-sources"><summary><h2>Sources</h2>'
            f'<span class="resume-sources">{e(bilan_sources(sources))}</span></summary><ol>'
            + "".join(f'<li id="source-{i + 1}"><a href="{e(u)}" rel="noopener">{titre_source_html(t)}</a> '
                      f'<span class="type-source type-{type_source(u)[0]}">{e(type_source(u)[1])}</span></li>'
                      for i, (t, u) in enumerate(sources))
            + '</ol><p class="note-sources">Chaque source a été ouverte et relue pour vérifier qu\'elle dit bien '
            f'ce que {objet} lui attribue. <a href="/methode-editoriale/">Comment les contenus sont écrits et vérifiés</a></p></details></section>')


# ---------------------------------------------------------------- pages

def construire_article(a, tous):
    corps_html = md(a["corps_md"])
    # Ancres sur les H2 + sommaire.
    titres = []
    def ancre(m):
        texte = texte_brut(m.group(1))
        ident = slugify_unicode(texte, "-")
        titres.append((ident, texte))
        return f'<h2 id="{ident}">{m.group(1)}</h2>'
    corps_html = re.sub(r"<h2>(.*?)</h2>", ancre, corps_html)
    corps_html = appels_de_source(corps_html, len(a["sources"]))
    # Schéma d'exercice ({{SCHEMA:nom}}, voir SCHEMAS) : tout exercice décrit dans un article a son schéma (22/10/2026).
    corps_html = remplacer_schemas(corps_html)
    tete_article = f"<style>{SCHEMA_CSS}</style>" if 'class="schema-resp' in corps_html else ""
    # Une seule offre : le guide (sauf « guide: aucun », ex. burn-out : consulter d'abord), avec un pont si besoin.
    offre = OFFRE if a["guide"] != "aucun" else None
    pont = PONTS.get(a["categorie"], "")
    if offre and len(titres) >= 3:
        # Après la 2e partie, avant le 3e intertitre.
        repere = f'<h2 id="{titres[2][0]}">'
        corps_html = corps_html.replace(repere, rappel_guide(offre, a["slug"], pont) + "\n" + repere, 1)
    intro_html = appels_de_source(md(a["intro"]), len(a["sources"])).replace("<p>", '<p class="chapo">', 1)
    sommaire = ""
    if len(titres) >= 3:
        sommaire = ('<nav class="sommaire" aria-label="Sommaire"><h2>Sommaire</h2><ol>'
                    + "".join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in titres) + "</ol></nav>")
    resume = ""
    if a["resume"]:
        resume = ('<section class="essentiel" aria-label="L\'essentiel"><h2>L\'essentiel en 30 secondes</h2><ul>'
                  + "".join(f"<li>{appels_de_source(md(p)[3:-4], len(a['sources']))}</li>" for p in a["resume"])
                  + "</ul></section>")
    faq_html = ""
    if a["faq"]:
        faq_html = ('<section class="faq"><h2 id="questions-frequentes">Questions fréquentes</h2>'
                    + "".join(f"<h3>{e(q)}</h3>{appels_de_source(md(r), len(a['sources']))}" for q, r in a["faq"])
                    + "</section>")
    suite_html = ""
    if a["suite"]:
        suite_html = f'<h2 id="pour-aller-plus-loin">Pour aller plus loin</h2>{appels_de_source(md(a["suite"]), len(a["sources"]))}'
    if offre:
        suite_html += carte_guide(offre, a["slug"], "h3", pont)
    sources_html = liste_sources(a["sources"]) if a["sources"] else ""
    photo = ""
    if a.get("images"):
        src, l, h = a["images"][1200]
        src_p = a["images"][640][0]
        # Le crédit n'est pas une légende de l'image : il va en bas de l'article (image simple, RGAA 1.9 sans objet).
        photo = (f'<figure class="photo photo-tete">' + teinte(f'<img src="{src}" srcset="{src_p} 640w, {src} 1200w" '
                 f'sizes="(max-width: 760px) 100vw, 740px" width="{l}" height="{h}" alt="{e(a["alt"])}" '
                 f'fetchpriority="high">', a) + '</figure>')
    # Préférer les renvois éditoriaux du texte à l'ordre alphabétique du catalogue.
    par_slug = {b["slug"]: b for b in tous}
    renvois = list(dict.fromkeys(re.findall(r"\]\(/([a-z0-9-]+)/", a["corps_md"] + "\n" + a["suite"])))
    renvois = [slug for slug in renvois if slug in par_slug and slug != a["slug"]]
    autres = [b for b in tous if b["slug"] != a["slug"] and b["slug"] not in renvois]
    def priorite(b):
        cible = f"/{a['slug']}/"
        retour = cible in (b["corps_md"] + b["suite"])
        return (not retour, b["categorie"] != a["categorie"], b["guide"] != a["guide"], b["titre"])
    proches = ([par_slug[slug] for slug in renvois] + sorted(autres, key=priorite))[:3]
    lies = ('<section><h2 id="a-lire-aussi">À lire aussi</h2>' + grille(proches) + "</section>")
    th = theme_de(a)
    nav_html, schema_ariane = ariane([("Accueil", "/")] + ([(th["nom"], f"/{th['slug']}/")] if th else [("Articles", "/articles/")])
                                     + [(a["titre"], None)])
    contenu = f"""<div class="etroit">
{nav_html}
<article>
<h1>{e(a['titre'])}</h1>
<p class="meta">{avatar(28, "avatar")}Par <a href="/a-propos/" rel="author">{e(SITE['auteur']['nom'])}</a>, {e(SITE['auteur']['metier'])} · Mis à jour le <time datetime="{a["maj"]}">{date_fr(a['maj'])}</time> · {a['lecture']} min de lecture</p>
{photo}
<p class="bilan-sources"><a href="#sources">{e(bilan_sources(a['sources']))}</a></p>
{intro_html}
{resume}
{sommaire}
{corps_html}
{suite_html}
{faq_html}
{bloc_epingle(a)}
{sources_html}
<p class="avertissement">{AUTEUR_HTML} Cet article donne des repères de bien-être fondés sur les sources citées. Il ne remplace pas une consultation : si tes symptômes durent, s'aggravent ou t'inquiètent, parles-en à ton médecin.{f" Crédit de la photo d'illustration : {e(a['credit'].replace('Photo : ', ''))}." if a.get("images") and a["credit"] else ""}</p>
{URGENCE_HTML}
</article>
{lies}
</div>"""
    schema_article = {
        "@context": "https://schema.org", "@type": "Article", "@id": f"{URL}/{a['slug']}/#article",
        "headline": a["titre"], "description": a["description"], "inLanguage": SITE["langue"],
        "datePublished": a["date"], "dateModified": a["maj"], "wordCount": a["mots"],
        "mainEntityOfPage": f"{URL}/{a['slug']}/", "author": auteur(), "publisher": editeur(),
        "about": a["mot_cle"], "keywords": a["mot_cle"], "articleSection": SITE["categories"][a["categorie"]],
        "isAccessibleForFree": True,
        "citation": [{"@type": "ScholarlyArticle" if type_source(u)[0] == "etude" else "CreativeWork", "name": t, "url": u}
                     for t, u in a["sources"]],
        "publishingPrinciples": URL + "/methode-editoriale/",
    }
    if a.get("images"):
        schema_article["image"] = [URL + u for u in a["images"]["formats"]]
    schemas = [schema_article, schema_ariane]
    if a["faq"]:
        schemas.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": texte_brut(md(r))}}
            for q, r in a["faq"]]})
    # Balises Open Graph « article » : lues par Pinterest pour les épingles enrichies (Rich Pins).
    meta_article = (f'<meta property="article:published_time" content="{a["date"]}">\n'
                    f'<meta property="article:modified_time" content="{a["maj"]}">\n'
                    f'<meta property="article:author" content="{e(SITE["auteur"]["nom"])}">\n'
                    f'<meta property="article:section" content="{e(SITE["categories"][a["categorie"]])}">')
    ecrire(f"{a['slug']}/index.html", page(a["titre_seo"], a["description"], f"/{a['slug']}/", contenu, schemas,
                                           a["images"]["og"] if a.get("images") else None, "article",
                                           meta_article=meta_article, image_alt=a["alt"] if a.get("images") else None,
                                           sans_guide=a["guide"] == "aucun", tete=tete_article))


# Polices de l'accueil : les mêmes @font-face que style.css (polices du site et polices de secours mises à l'échelle).
POLICES_CSS = "\n".join(l.rstrip() for l in open(os.path.join(RACINE, "contenu", "style.css"), encoding="utf-8")
                        if l.startswith("@font-face"))
# L'accueil ne vise pas « baisser le cortisol » : c'est le mot-clé de l'article dédié (pas deux pages sur la même recherche).
TITRE_ACCUEIL = "Stress et sommeil : gestes anti-stress naturels étudiés"
DESCRIPTION_ACCUEIL = ("Test stress et anxiété en 2 minutes (questionnaire validé GAD-7) et ton profil, puis les gestes "
                       "anti-stress naturels étudiés par la science pour mieux dormir.")


def cartes_lecture(articles, image_en_ligne=False):
    """Cartes d'articles de l'accueil (verre sombre). image_en_ligne : image intégrée (artefact)."""
    cartes = []
    for a in articles[:6]:
        img = ""
        if a.get("images"):
            src, l, h = a["images"][640]
            if image_en_ligne:
                import base64
                donnees = base64.b64encode(open(os.path.join(SORTIE, src.lstrip("/")), "rb").read()).decode()
                src = "data:image/webp;base64," + donnees
            img = teinte(f'<img src="{src}" width="{l}" height="{h}" alt="" loading="lazy" decoding="async">', a)
        lien = (URL if image_en_ligne else "") + f"/{a['slug']}/"
        cartes.append(f'<li><a class="carte-lecture" href="{lien}">{img}<div class="corps">'
                      f'<p class="etiquette">{e(SITE["categories"][a["categorie"]])}</p>'
                      f'<h3>{e(a["titre"])}</h3><p class="resume">{e(a["description"])}</p>'
                      f'<p class="carte-meta">{a["lecture"]} min de lecture</p></div></a></li>')
    return "".join(cartes)


def autres_sujets(articles, image_en_ligne=False):
    """Liens vers les articles qui n'ont pas de carte sur l'accueil (audit du 13/10/2026 : les 14 reliés depuis l'accueil)."""
    base = URL if image_en_ligne else ""
    return "".join(f'<li><a href="{base}/{a["slug"]}/">{e(a["titre"])}</a></li>' for a in articles[6:])


def faq_accueil(source):
    return [(texte_brut(q), texte_brut(r)) for q, r in
            re.findall(r"<summary><h3>(.*?)</h3></summary>\s*<p>(.*?)</p>", source, re.S)]


def construire_accueil(articles):
    """Accueil : page unique « biophilic dark » (contenu/accueil.html), reliée aux articles et à la formation."""
    source = open(os.path.join(RACINE, "contenu", "accueil.html"), encoding="utf-8").read()
    source = source.replace("<!--@PIED-->", pied("{{B}}", "wrap"))
    source = source.replace('<div id="test-ecran"><noscript><p>Ce test a besoin de JavaScript pour calculer ton score dans ton navigateur.</p></noscript></div>',
                            f'<div id="test-ecran">{test_sans_js("{{B}}")}</div>')
    # Menus de l'accueil = menus communs ; « Le test » mène au test intégré à la page.
    accueil = lambda h: "#test" if h == "/test-stress-anxiete/" else "{{B}}" + h
    source = (source.replace("<!--@NAV_LIENS-->", "\n      ".join(f'<li><a href="{accueil(h)}">{t}</a></li>' for h, t in NAV_PRINCIPALE))
              .replace("<!--@MENU_LIENS-->", "\n  ".join(f'<li><a href="{accueil(h)}" tabindex="-1"' + (' aria-current="page"' if h == "/" else "")
                                                         + f'>{t}</a></li>' for h, t in MENU_MOBILE))
              .replace("<!--@MENU_SANS_JS-->", MENU_SANS_JS))
    corps = (source.replace("/*@POLICES*/", POLICES_CSS).replace("/*@TEST_CSS*/", css_test()).replace("{{B}}", "")
             .replace("{{ARTICLES}}", cartes_lecture(articles)).replace("{{AUTRES_SUJETS}}", autres_sujets(articles)).replace("/*@TEST_JS*/", script_test(articles))
             .replace("/*@MENU_CSS*/", MENU_CSS).replace("/*@MENU_JS*/", MENU_JS)
             .replace("/*@THEME_CSS*/", THEME_CSS).replace("<!--@THEME_BOUTON-->", THEME_BOUTON))
    corps = insecables(corps)
    # La feuille de style de l'accueil va dans <head> (HTML valide : pas de <style> dans <body>).
    m_style = re.match(r"\s*(<style>.*?</style>)", corps, flags=re.S)
    style_accueil, corps = (m_style.group(1), corps[m_style.end():]) if m_style else ("", corps)
    faq = faq_accueil(source)
    schemas = [
        {"@context": "https://schema.org", "@type": "WebSite", "@id": URL + "/#site", "name": SITE["nom"],
         # Nom du site affiché par Google au-dessus des résultats (variantes reconnues du même nom).
         "alternateName": ["Clarte Mentale", "contactapaisement-mental.fr"],
         "url": URL + "/", "inLanguage": SITE["langue"], "description": DESCRIPTION_ACCUEIL,
         "publisher": {"@id": URL + "/#organisation"}},
        {"@context": "https://schema.org", **editeur(), "description": SITE["description"], "founder": auteur()},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq]},
    ]
    blocs_ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False, separators=(",", ":"))}</script>'
                         for s in schemas)
    verif = SITE.get("pinterest_verification")
    html_page = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
{THEME_TETE}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(TITRE_ACCUEIL)}</title>
<meta name="description" content="{e(DESCRIPTION_ACCUEIL)}">
<link rel="canonical" href="{URL}/">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="theme-color" content="#0F1724">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{e(SITE['nom'])}">
<meta property="og:type" content="website">
<meta property="og:title" content="Ton système nerveux mérite une trêve | {e(SITE['nom'])}">
<meta property="og:description" content="{e(DESCRIPTION_ACCUEIL)}">
<meta property="og:url" content="{URL}/">
<meta property="og:image" content="{URL}/img/og-defaut.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(ALT_OG_DEFAUT)}">
<meta name="twitter:card" content="summary_large_image">
{f'<meta name="p:domain_verify" content="{verif}">' if verif else ""}
{balise_google("/")}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{e(SITE['nom'])}" href="/feed.xml">
<link rel="preload" href="/polices/syne.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/polices/plus-jakarta-sans.woff2" as="font" type="font/woff2" crossorigin>
{blocs_ld}
{style_accueil}
</head>
<body>
<a class="saut" href="#contenu">Aller au contenu</a>
{corps}
{balise_mesure()}
{balise_ga4("/")}
</body>
</html>
"""
    ecrire("index.html", html_page)
    if os.environ.get("ARTEFACT"):
        # Version artefact (aperçu claude.ai) : liens absolus, images intégrées, polices Google (seul hôte admis).
        polices = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700'
                   '&family=Syne:wght@500;600;700;800&display=swap">')
        artefact = (f"<title>{e(TITRE_ACCUEIL)}</title>\n"
                    f'<meta name="description" content="{e(DESCRIPTION_ACCUEIL)}">\n{polices}\n'
                    + source.replace("/*@POLICES*/", "").replace("/*@TEST_CSS*/", css_test()).replace("{{B}}", URL)
                    .replace("{{ARTICLES}}", cartes_lecture(articles, image_en_ligne=True)).replace("{{AUTRES_SUJETS}}", autres_sujets(articles, image_en_ligne=True))
                    .replace("/*@TEST_JS*/", script_test(articles, URL))
                    .replace("/*@MENU_CSS*/", MENU_CSS).replace("/*@MENU_JS*/", MENU_JS)
             .replace("/*@THEME_CSS*/", THEME_CSS).replace("<!--@THEME_BOUTON-->", THEME_BOUTON))
        open(os.environ["ARTEFACT"], "w", encoding="utf-8").write(artefact)


def construire_liste(articles):
    blocs = []
    for cle, nom in SITE["categories"].items():
        lot = [a for a in articles if a["categorie"] == cle]
        if lot:
            th = SITE.get("themes", {}).get(cle)
            lien = f' <a class="voir-theme" href="/{th["slug"]}/">Voir le thème</a>' if th else ""
            blocs.append(f'<h2 id="{cle}">{e(nom)}{lien}</h2>' + grille(lot))
    nav_html, schema_ariane = ariane([("Accueil", "/"), ("Articles", None)])
    contenu = f"""<div class="large">{nav_html}
<h1>Tous les articles</h1>
<p class="chapo">Cherche un article à partir de la situation que tu vis : la tête pleine au coucher, un symptôme qui t’inquiète ou les tâches auxquelles tu penses pour tout le monde.</p>
<p>Pour passer d’un texte à un exercice, ouvre les <a href="/ressources-libres/">audios et la fiche imprimable</a>. Pour noter plusieurs nuits, utilise l’<a href="/agenda-du-sommeil/">exemple d’agenda à recopier</a>.</p>
<h2 id="par-ou-commencer">Par où commencer ?</h2>
<ul>
<li>Ton mental tourne au moment de dormir : <a href="/ruminations-le-soir/">ruminations le soir</a>, puis <a href="/respiration-pour-dormir/">respiration pour dormir</a>.</li>
<li>Tu te réveilles la nuit et n'arrives plus à te rendormir : <a href="/reveil-4h-du-matin/">réveil à 4 h du matin</a>.</li>
<li>L'angoisse monte le soir, avec des signes dans le corps : <a href="/angoisse-le-soir/">angoisse le soir et la nuit</a>.</li>
<li>Tu te sens tendu toute la journée : <a href="/calmer-son-systeme-nerveux/">calmer son système nerveux</a>.</li>
<li>Tu penses à tout, tout le temps : <a href="/charge-mentale/">charge mentale</a> ; si l'épuisement dure : <a href="/signes-du-burn-out/">signes du burn-out</a>.</li>
<li>Tu ne sais pas par où commencer : le <a href="/test-stress-anxiete/">test de stress et d'anxiété</a> te propose des articles selon tes réponses.</li>
</ul>
{''.join(blocs)}</div>"""
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Tous les articles",
              "url": URL + "/articles/", "inLanguage": SITE["langue"],
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": f"{URL}/{a['slug']}/", "name": a["titre"]}
                  for i, a in enumerate(articles)]}}
    ecrire("articles/index.html", page(f"Articles sur le stress et le sommeil | {SITE['nom']}",
                                       "Tous les articles de Clarté Mentale : ruminations du soir, réveils nocturnes, cortisol, nerf vague, charge mentale, burn-out.",
                                       "/articles/", contenu, [schema, schema_ariane], nav="/articles/"))


def construire_theme(cle, articles):
    """Page thème : définition, « par où commencer ? », articles du thème et guide adapté."""
    th = SITE["themes"][cle]
    lot = [a for a in articles if a["categorie"] == cle]
    par_slug = {a["slug"]: a for a in articles}
    lignes = "".join(f'<tr><th scope="row">{e(sit)}</th><td data-label="À lire"><a href="/{s}/">{e(par_slug[s]["titre"])}</a></td></tr>'
                     for sit, s in th["par_ou_commencer"])
    tableau = ('<div class="tableau"><table><thead><tr><th scope="col">Ta situation</th><th scope="col">À lire</th></tr></thead>'
               f"<tbody>{lignes}</tbody></table></div>")
    autres = [t for k, t in SITE["themes"].items() if k != cle]
    # Résumés « L'essentiel » des articles (contenu déjà sourcé dans chaque article) : une vraie page de
    # synthèse plutôt qu'une simple liste de liens, que Google tarde à indexer (12/10/2026).
    essentiel = "".join(f'<h3><a href="/{a["slug"]}/">{e(a["titre"])}</a></h3>'
                        + md("\n".join("- " + re.sub(r"\s*(\[\d+\])+", "", p) for p in a["resume"]))
                        for a in lot if a["resume"])
    nav_html, schema_ariane = ariane([("Accueil", "/"), (th["nom"], None)])
    contenu = f"""<div class="large">{nav_html}
<h1>{e(th['titre'])}</h1>
{''.join(f'<p class="chapo">{e(p)}</p>' if i == 0 else f'<p>{e(p)}</p>' for i, p in enumerate(th['intro']))}
<h2 id="par-ou-commencer">Par où commencer ?</h2>
{tableau}
<h2 id="essentiel">L'essentiel de chaque article</h2>
<p>Les points clés de chaque article du thème, en bref. Le détail, les sources et la section « Quand consulter ? » sont dans l'article.</p>
{essentiel}
<h2 id="articles">Les articles du thème</h2>
{grille(lot)}
{carte_guide(OFFRE, None, "h2", PONTS.get(cle, "")) if th.get('guide') in SITE['guides'] else ''}
<p class="autres-themes">Autres thèmes : {' · '.join(f'<a href="/{t["slug"]}/">{e(t["nom"])}</a>' for t in autres)} · <a href="/articles/">tous les articles</a></p>
</div>"""
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": th["titre"],
              "description": th["description"], "url": f"{URL}/{th['slug']}/", "inLanguage": SITE["langue"],
              "isPartOf": {"@id": URL + "/#site"}, "publisher": {"@id": URL + "/#organisation"},
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": f"{URL}/{a['slug']}/", "name": a["titre"]}
                  for i, a in enumerate(lot)]}}
    ecrire(f"{th['slug']}/index.html", page(th["titre_seo"], th["description"], f"/{th['slug']}/",
                                            contenu, [schema, schema_ariane]))


GUIDE_FAQ = [
    ("Le guide est-il vraiment gratuit ?",
     "Oui. Il suffit d'une adresse e-mail : aucun paiement, aucune carte bancaire."),
    ("Que devient mon adresse e-mail ?",
     "Elle sert uniquement à t'envoyer le guide, des conseils pour tes soirées et la présentation du programme complet. "
     "Tu peux te désinscrire en un clic depuis chaque e-mail. Le détail est dans les [mentions légales](/mentions-legales/)."),
    ("Le guide remplace-t-il un avis médical ?",
     "Non. Ce sont des repères de bien-être. Si tes difficultés de sommeil durent depuis plusieurs semaines, ou si elles "
     "pèsent sur tes journées, parles-en à ton médecin traitant."),
]


def construire_guides():
    g = SITE["guides"][OFFRE]
    nav_html, schema_ariane = ariane([("Accueil", "/"), ("Guide gratuit", None)])
    points = "".join(f"<li>{e(p)}</li>" for p in g["points"])
    faq = "".join(f"<h3>{e(q)}</h3>{md(r)}" for q, r in GUIDE_FAQ)
    contenu = f"""<div class="etroit">{nav_html}
<h1>Le guide gratuit « {e(g['titre'])} »</h1>
<p class="chapo">Pour passer de la lecture à la pratique, le soir, quand le mental tourne en boucle au moment de dormir.</p>
{carte_guide(OFFRE, titre_niveau='h2')}
<p>L'inscription se fait sur une page sécurisée hébergée par systeme.io. Tu peux te désinscrire en un clic à tout moment.</p>
<h2 id="pour-qui">À qui s'adresse ce guide ?</h2>
<p>Ce guide s'adresse aux personnes dont le mental s'emballe au moment de dormir : pensées qui tournent en boucle, soucis du lendemain qui reviennent dès que la lumière s'éteint, difficulté à « couper » après une journée chargée. Si c'est ton cas, l'article sur les <a href="/ruminations-le-soir/">ruminations le soir</a> explique pourquoi le cerveau s'emballe à ce moment-là.</p>
<h2 id="choisir-le-bon-support">Lire le guide ou essayer l’exercice tout de suite ?</h2>
<p>Si tu veux un document à garder, choisis le guide PDF. Si tu n’as que quelques minutes, teste d’abord <a href="/la-formation/#soir-1">le premier exercice en accès libre</a> : il est disponible en vidéo sous-titrée et en texte, sans inscription. Tu peux choisir le support après l’avoir essayé.</p>
<h2 id="contenu-du-guide">Que contient le guide ?</h2>
<p>Le guide « {e(g['titre'])} » est un PDF pratique, pensé pour le soir, sans matériel :</p>
<ul class="liste">{points}</ul>
<p>Tu le reçois par e-mail tout de suite après ton inscription.</p>
<h2 id="des-ce-soir">Que faire dès ce soir ?</h2>
<p>Sans attendre le guide, tu peux déjà poser les bases avec la <a href="/routine-du-soir-anti-stress/">routine du soir en 7 étapes</a>, ou écouter un <a href="/respiration-guidee/">audio de respiration guidée</a> au lit, écran éteint. Si tu te réveilles la nuit, lis ce qu'il faut faire en cas de <a href="/reveil-4h-du-matin/">réveil à 4 h du matin</a>.</p>
<section class="faq" aria-labelledby="questions-guide"><h2 id="questions-guide">Questions fréquentes</h2>{faq}</section>
</div>"""
    schema_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": texte_brut(md(r))}} for q, r in GUIDE_FAQ]}
    ecrire("guides-gratuits/index.html", page(f"Guide gratuit : {g['titre'][0].lower()}{g['titre'][1:]}",
                                              f"Guide gratuit « {g['titre']} » : routine anti-rumination au lit, exercices pour "
                                              "calmer le mental, calendrier de 30 jours.",
                                              "/guides-gratuits/", contenu, [schema_ariane, schema_faq], nav="/guides-gratuits/"))


COMPARATIF_FORMATION = """| | Guide gratuit | Formation |
|---|---|---|
| Format | Un PDF à télécharger | 6 modules, près de 30 leçons courtes, des audios guidés et un kit de 7 fiches à imprimer |
| Ce qu'on y travaille | Une routine anti-rumination à faire au lit et des exercices pour calmer le mental le soir | Apaiser le système nerveux, sortir des ruminations sans lutter, un rituel du soir en 3 versions, les réveils nocturnes et les situations particulières (travail qui suit jusqu'au lit, nuits hachées de parent, horaires décalés) |
| Le rythme | Un calendrier de 30 jours | Le parcours des 28 soirs : une action par soir, avec une auto-évaluation aux jours 1, 14 et 28 |
| Les audios | Aucun | Des audios guidés à écouter au lit, dont un audio express d’environ 2 minutes |
| L’accès | Gratuit | Programme payant, paiement unique, garantie de 7 jours |"""


def construire_formation():
    f = SITE["formation"]
    achat = f"{f['url']}?utm_source=site&utm_medium=page&utm_campaign=la-formation"
    def liste(points, classe=""):
        return f'<ul class="{classe}">' + "".join(f"<li>{e(p)}</li>" for p in points) + "</ul>"
    modules = "".join(f'<div class="module"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in f["modules"])
    faq = "".join(f"<h3>{e(q)}</h3><p>{e(r)}</p>" for q, r in f["faq"])
    prix = f"""<div class="prix"><p><strong>Programme payant</strong> · {e(f['prix_detail'])}</p>
<a class="bouton" href="{achat}">{e(f['bouton'])}</a>
<p class="petit">{e(f['garantie'])}</p>
<p class="petit">Paiement sécurisé sur systeme.io (carte bancaire ou Apple Pay). <a href="{f['url_cgv']}">Conditions générales de vente</a>.</p></div>"""
    nav_html, schema_ariane = ariane([("Accueil", "/"), ("La formation", None)])
    contenu = f"""<div class="etroit">{nav_html}
<p class="surtitre">La formation Clarté Mentale</p>
<h1>{e(f['titre'])}</h1>
<p class="chapo">{e(f['sous_titre'])}</p>
<p><a href="#soir-1">Essayer le premier exercice, sans inscription ↓</a></p>
{prix}
<h2>Quand la journée continue au lit</h2>
{liste(f['reconnais'])}
<p>Tu éteins la lumière et tu repenses à un message du travail, puis à ce que tu dois faire demain. Le programme propose de commencer par une seule chose à essayer ce soir. Si tu veux d’abord comprendre ce qui se passe, lis <a href="/ruminations-le-soir/">l’article sur les pensées qui reviennent au coucher</a> ou <a href="/calmer-son-systeme-nerveux/">les repères sur le stress et le système nerveux</a>.</p>
<section id="soir-1" aria-labelledby="titre-soir-1" style="margin:30px 0;padding:clamp(12px,3vw,26px);border:1px solid var(--lisere-fort);border-radius:var(--rayon);background:var(--verre)">
<p class="surtitre">Aperçu gratuit · Soir 1 sur 28</p>
<h2 id="titre-soir-1" style="margin:10px 0 8px">Deux soupirs guidés avant d’éteindre</h2>
<p>Quand tu es au lit mais que ta journée tourne encore dans ta tête, essaie ces deux soupirs. Prends une minute pour t’installer, laisser résonner le bol chantant et suivre deux soupirs à ton rythme. La vidéo est sous-titrée.</p>
<video controls playsinline preload="none" width="864" height="648" poster="/videos/soir-1-relaxation.jpg" aria-label="Deux soupirs guidés avant d’éteindre, vidéo sous-titrée en français" style="display:block;width:100%;height:auto;border-radius:12px;background:#0f1724">
<source src="/videos/soir-1-relaxation.mp4" type="video/mp4">
<a href="/videos/soir-1-relaxation.mp4">Ouvrir la vidéo de l’exercice</a>
</video>
<p class="petit">Images : <a href="https://www.pexels.com/video/woman-meditating-on-her-bedroom-6892462/">Mikhail Nilov, Pexels</a>. Bol chantant : <a href="https://freesound.org/people/steffcaffrey/sounds/449951/">steffcaffrey, Freesound (CC0)</a>.</p>
<details style="margin:16px 0;padding:10px 12px;border:1px solid var(--lisere);border-radius:12px">
<summary style="cursor:pointer;font-weight:700">Faire l’exercice sans vidéo</summary>
<ol style="padding-left:22px">
<li>Assieds-toi ou allonge-toi comme tu es bien. Inspire doucement par le nez.</li>
<li>Sans souffler entre les deux, ajoute une toute petite inspiration. Inutile de remplir tes poumons au maximum.</li>
<li>Laisse l’air sortir lentement par la bouche, sans pousser. Reprends une respiration naturelle avant de recommencer si tu en as besoin.</li>
</ol>
<p>Essaie une deuxième fois si le geste est confortable. Si tu ressens un inconfort, arrête l’exercice et respire normalement. Remarque simplement si ta mâchoire ou tes épaules ont changé, sans chercher à provoquer quoi que ce soit.</p>
</details>
<div style="padding-top:16px;border-top:1px solid var(--lisere-fort)">
<h3 style="margin:0 0 6px">Garde d’autres exercices sous la main</h3>
<p>Reçois le guide gratuit pour les soirs où les pensées tournent en boucle, puis des conseils et une présentation de la formation par e-mail. Désinscription à tout moment.</p>
<a class="bouton" href="https://lp.contactapaisement-mental.fr/tonguide?utm_source=site&amp;utm_medium=page&amp;utm_campaign=apercu-formation&amp;utm_content=soir-1">Recevoir le guide gratuit</a>
</div>
</section>
<h2>Ce qu’il te faut pour faire le premier soir</h2>
<p>Un endroit où tu peux t’installer et quelques minutes suffisent pour essayer l’aperçu. Tu n’as pas besoin d’acheter le programme pour voir si le rythme te convient. Si tu veux d’abord comprendre ce qui se passe au milieu de la nuit, lis les <a href="/reveil-4h-du-matin/">repères sur les réveils nocturnes</a>.</p>
<h2>Ce que contient le programme</h2>
<p>6 modules, près de 30 leçons courtes et sans jargon, des audios guidés et un kit de fiches à imprimer. Accès depuis ton téléphone, ta tablette ou ton ordinateur.</p>
<div class="modules">{modules}</div>
<h2>Guide gratuit ou formation : quelle différence ?</h2>
<p>Le guide gratuit est une première marche ; la formation reprend la même approche et va beaucoup plus loin. Voici ce qui change :</p>
{md(COMPARATIF_FORMATION)}
<div class="deux-listes">
<div><h2>C'est pour toi si…</h2>{liste(f['pour_toi'], 'oui')}</div>
<div><h2>Ce n'est pas pour toi si…</h2>{liste(f['pas_pour_toi'], 'non')}</div>
</div>
<h2>Avant de choisir</h2>
<p>Je n’ai pas encore de témoignages clients à partager. Pour te faire une idée du format, tu peux <a href="#soir-1">essayer le premier exercice</a> avant de décider.</p>
{prix}
<section class="faq"><h2>Questions fréquentes</h2>{faq}</section>
<p class="avertissement">Ce programme propose des outils de bien-être. Il ne constitue ni un traitement médical ni une thérapie et ne remplace pas l'avis d'un professionnel de santé. Si tes difficultés de sommeil durent depuis plusieurs mois ou s'accompagnent d'un moral très bas, parles-en à ton médecin.</p>
{URGENCE_HTML}
</div>"""
    schema_cours = {
        "@context": "https://schema.org", "@type": "Course", "@id": URL + "/la-formation/#formation",
        "name": f["titre"], "description": f["sous_titre"], "inLanguage": SITE["langue"],
        "provider": {"@id": URL + "/#organisation", "@type": "Organization", "name": SITE["nom"], "url": URL + "/"},
        "url": URL + "/la-formation/",
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online"},
        # Ce que le programme apprend (audit du 13/10/2026 : des compétences, pas des titres de modules ni une durée fausse).
        "teaches": ["Calmer son système nerveux le soir", "Sortir des ruminations au coucher",
                    "Construire un rituel du soir", "Réagir aux réveils nocturnes"],
    }
    schema_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in f["faq"]]}
    ecrire("la-formation/index.html", page("Formation sommeil : le programme des 28 soirs",
                                           "Programme en ligne pour calmer le mental le soir : 6 modules courts, audios guidés, parcours de 28 soirs, kit de fiches. Essaie le premier soir gratuitement.",
                                           "/la-formation/", contenu, [schema_cours, schema_faq, schema_ariane],
                                           nav="/la-formation/", sans_guide=True))


# ---------------------------------------------------------------- test stress et anxiété (GAD-7 + profil)

DOSSIER_TEST = os.path.join(RACINE, "contenu", "test")
def test_sans_js(base=""):
    """Version papier du GAD-7 si JavaScript ne fonctionne pas : mêmes questions mot pour mot que le test (lues dans
    test.js), calcul du score, seuils du manuel et conseils ; le guide n'est proposé que sous 15 points (comme le test)."""
    js = open(os.path.join(DOSSIER_TEST, "test.js"), encoding="utf-8").read()
    questions = re.findall(r'\{ partie: 1, texte: "([^"]+)" \}', js)
    echelle = json.loads(re.search(r"var ECHELLE = (\[.*?\]);", js).group(1))
    consigne = re.search(r'var CONSIGNE_GAD = "([^"]+)";', js).group(1)
    assert len(questions) == 7 and len(echelle) == 4
    g = SITE["guides"][OFFRE]
    lien_guide = f"{g['url']}?utm_source=site&utm_medium=test&utm_campaign=test-stress&utm_content=sans-javascript"
    return f"""<noscript><div class="test-papier">
<p><strong>Ton navigateur n'exécute pas JavaScript : voici la version papier du questionnaire GAD-7.</strong> Note tes réponses sur une feuille, puis additionne tes points. Rien n'est envoyé.</p>
<p>{e(consigne)}</p>
<ol class="liste">{"".join(f"<li>{e(q)}</li>" for q in questions)}</ol>
<p>Pour chaque question : {" ; ".join(f"« {e(x)} » = {i} point{'s' if i > 1 else ''}" for i, x in enumerate(echelle))}. Ton score est la somme des 7 réponses, de 0 à 21.</p>
<ul class="liste">
<li><strong>0 à 4</strong> : peu de symptômes d'anxiété ces deux dernières semaines.</li>
<li><strong>5 à 9</strong> : symptômes d'anxiété légers, fréquents en période chargée.</li>
<li><strong>10 à 14</strong> : symptômes modérés. C'est le seuil à partir duquel les auteurs du questionnaire recommandent d'en parler à un professionnel : ton médecin traitant ou un psychologue.</li>
<li><strong>15 à 21</strong> : symptômes sévères, un signal d'alerte. Prends rendez-vous avec ton médecin sans attendre.</li>
</ul>
<p>Ce questionnaire ne pose pas de diagnostic. En cas d'urgence, appelle le <a href="tel:15">15</a> ou le <a href="tel:112">112</a> ; en cas de pensées suicidaires, le <a href="tel:3114">3114</a> (gratuit, 24 h/24).</p>
<p>Si ton score est inférieur à 15 et que le mental s'emballe au moment de dormir, le guide gratuit « {e(g['titre'])} » propose une routine anti-rumination à faire au lit : <a href="{e(lien_guide)}">{e(g['bouton'])}</a>. Tu peux aussi lire <a href="{base}/ruminations-le-soir/">ruminations le soir : 6 techniques</a> ou <a href="{base}/calmer-son-systeme-nerveux/">calmer son système nerveux</a>.</p>
</div></noscript>"""


def instrument_test(base=""):
    return f"""<div class="instrument" id="test-stress" aria-live="polite">
<div class="progression"><span id="test-compteur">Question 1 sur 13</span><div class="barre" aria-hidden="true"><span id="test-barre"></span></div></div>
<div id="test-ecran">{test_sans_js(base)}</div>
</div>"""


def css_test():
    return open(os.path.join(DOSSIER_TEST, "test.css"), encoding="utf-8").read()


def script_test(articles, base=""):
    """Moteur du test (contenu/test/test.js) avec les titres d'articles et les guides du site."""
    donnees = (f"var ARTICLES = {json.dumps({a['slug']: a['titre'] for a in articles}, ensure_ascii=False)};\n"
               f"  var GUIDES = {json.dumps({c: {k: g[k] for k in ('titre', 'type', 'rappel', 'bouton', 'url')} for c, g in SITE['guides'].items() if c == OFFRE}, ensure_ascii=False)};")
    js = open(os.path.join(DOSSIER_TEST, "test.js"), encoding="utf-8").read()
    return js.replace("/*@DONNEES*/", donnees.replace("</", "<\\/")).replace("{{B}}", base)


def construire_page_outil(fichier, chemin, nom_court, marqueurs, duree, tete="", script="", schemas_en_plus=(),
                          sans_guide=False, apres=None):
    """Page « outil » sourcée (test, audios) : texte en markdown avec des marqueurs {{…}} remplacés par l'outil,
    sections « Questions fréquentes » et « Sources » comme dans les articles. apres : retouche du HTML du corps
    (ex. un cadre par exercice sur la fiche) ; sans_guide : aucune offre dans l'en-tête ni le menu."""
    entete, corps = lire_entete(os.path.join(RACINE, "contenu", "pages", fichier))
    intro, faq, sources, corps_md = "", [], [], []
    for titre, texte in decouper_sections(corps):
        cle = (titre or "").lower()
        if cle == "questions fréquentes":
            faq = [(q.strip(), r.strip()) for q, r in re.findall(r"^### +(.+?)\s*\n(.*?)(?=^### |\Z)", texte, flags=re.M | re.S)]
        elif cle == "sources":
            sources = [(a.strip(), b.strip()) for a, b in re.findall(r"^\s*\d+\.\s*\[(.+?)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", texte, flags=re.M)]
        elif titre is None:
            intro = texte
        else:
            corps_md.append(f"## {titre}\n\n{texte}")
    nb = len(sources)
    intro_html = appels_de_source(md(intro), nb).replace("<p>", '<p class="chapo">', 1)
    for marqueur, contenu_outil in marqueurs.items():
        intro_html = intro_html.replace(f"<p>{marqueur}</p>", contenu_outil)
    corps_html = appels_de_source(md("\n\n".join(corps_md)), nb)
    corps_html = re.sub(r"<h2>(.*?)</h2>", lambda m: f'<h2 id="{slugify_unicode(texte_brut(m.group(1)), "-")}">{m.group(1)}</h2>', corps_html)
    corps_html = remplacer_schemas(corps_html)
    if apres:
        corps_html = apres(corps_html)
    if 'class="schema-resp' in corps_html:
        tete += f"<style>{SCHEMA_CSS}</style>"
    faq_html = ('<section class="faq"><h2 id="questions-frequentes">Questions fréquentes</h2>'
                + "".join(f"<h3>{e(q)}</h3>{appels_de_source(md(r), nb)}" for q, r in faq) + "</section>") if faq else ""
    nav_html, schema_ariane = ariane([("Accueil", "/"), (nom_court, None)])
    contenu = f"""<div class="etroit">{nav_html}
<h1>{e(entete['titre'])}</h1>
<p class="meta">{avatar(28, "avatar")}Par <a href="/a-propos/" rel="author">{e(SITE['auteur']['nom'])}</a>, {e(SITE['auteur']['metier'])} · Mis à jour le <time datetime="{entete['maj']}">{date_fr(entete['maj'])}</time> · {duree}</p>
<p class="bilan-sources"><a href="#sources">{e(bilan_sources(sources))}</a></p>
{intro_html}
{corps_html}
{faq_html}
{liste_sources(sources, "la page")}
<p class="avertissement">{relecture_html(entete) or AUTEUR_HTML.replace("Cet article n'a pas encore été relu", "Cette page n'a pas encore été relue")} Cette page donne des repères de bien-être, pas un diagnostic ni un traitement. Si tes symptômes durent, s'aggravent ou t'inquiètent, parles-en à ton médecin.</p>
{URGENCE_HTML}
</div>
{f"<script>{script}</script>" if script else ""}"""
    schemas = [
        {"@context": "https://schema.org", "@type": "WebPage", "@id": URL + chemin + "#page", "url": URL + chemin,
         "name": entete["titre"], "description": entete["description"], "inLanguage": SITE["langue"],
         "dateModified": entete["maj"], "author": auteur(), "publisher": editeur(), "isAccessibleForFree": True,
         **({"reviewedBy": {"@type": "Person", "name": entete["relu_par"], "jobTitle": entete["relu_profession"],
                            "url": entete["relu_lien"]}, "lastReviewed": entete["relu_le"]} if entete.get("relu_par") else {}),
         "citation": [{"@type": "ScholarlyArticle" if type_source(u)[0] == "etude" else "CreativeWork", "name": t, "url": u}
                      for t, u in sources],
         "publishingPrinciples": URL + "/methode-editoriale/"},
        *([{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": texte_brut(md(r))}} for q, r in faq]}] if faq else []),
        schema_ariane, *schemas_en_plus,
    ]
    ecrire(chemin.strip("/") + "/index.html", page(entete["titre_seo"], entete["description"], chemin, contenu, schemas,
                                                   nav=chemin, tete=tete, sans_guide=sans_guide))
    return entete


# ---------------------------------------------------------------- schémas et illustrations des exercices (22/10/2026)

# Consigne de l'utilisateur (22/10/2026) : « Quand tu mets des exercices, faut faire des schémas […] des dessins. » Tout
# exercice décrit sur le site a son schéma, dessiné ici en SVG (aucune image générée), qui reprend exactement la consigne
# écrite (mêmes durées, même ordre). Lisible en noir et blanc : chaque phase a son motif (hachures = inspirer, points =
# retenir, trait seul = expirer) et son libellé ; couleurs = currentColor et --brume (variantes claire et sombre).
# Dans un texte de page, une ligne {{SCHEMA:nom}} donne le schéma seul, {{VISUEL:nom}} l'illustration et le schéma côte à côte.
SCHEMA_CSS = """.schema-resp { margin: 18px 0 20px; color: var(--champagne); }
.schema-resp svg { display: block; width: 100%; max-width: 460px; height: auto; overflow: visible; }
.schema-resp text { fill: currentColor; font-family: inherit; }
.schema-resp .fort { font-weight: 700; }
.schema-resp .trait { fill: none; stroke: currentColor; stroke-width: 2.6; stroke-linejoin: round; stroke-linecap: round; }
.schema-resp .fin { fill: none; stroke: currentColor; stroke-width: 1; }
.schema-resp .repere { fill: none; stroke: currentColor; stroke-width: 1; stroke-dasharray: 3 3; opacity: .7; }
.schema-resp .fleche { fill: currentColor; }
.schema-resp .motif-trait { stroke: var(--brume); stroke-width: 1.6; }
.schema-resp .motif-point { fill: var(--brume); }
.schema-etiquettes { display: grid; max-width: 460px; padding: 0 3.9%; box-sizing: border-box; margin-top: 4px;
  font-size: 14px; line-height: 1.25; text-align: center; }
.schema-etiquettes span { padding: 0 2px; hyphens: auto; }
@media (max-width: 480px) { .schema-etiquettes { font-size: 12.5px; padding: 0 2%; } .schema-etiquettes span { padding: 0 1px; } }
.schema-etiquettes strong { display: block; }
.schema-carree svg { max-width: 330px; }
.schema-resp figcaption { font-size: 15px; color: var(--champagne-doux); margin-top: 6px; max-width: 460px; }
.visuel-ex { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 18px; margin: 16px 0 18px; }
.visuel-ex img { width: 150px; height: auto; border-radius: 14px; flex: none; }
.visuel-ex .schema-resp { flex: 1 1 260px; margin: 0; }
@media print {
  .schema-resp, .schema-resp * { color: #000 !important; }
  .schema-resp .motif-trait { stroke: #000 !important; }
  .schema-resp .motif-point { fill: #000 !important; }
  .schema-resp { margin: 3pt 0 4pt; break-inside: avoid; }
  .schema-resp svg { max-width: none; }
  .schema-carree svg { max-width: 52mm; margin: 0 auto; }
  .schema-etiquettes { max-width: none; font-size: 7.6pt; line-height: 1.2; margin-top: 1pt; }
  .schema-resp figcaption { font-size: 7.4pt; line-height: 1.25; margin-top: 2pt; max-width: none; }
  .visuel-ex { flex-wrap: nowrap; gap: 0 6pt; margin: 3pt 0 4pt; break-inside: avoid; }
  .visuel-ex img { width: 25mm; border-radius: 3pt; }
  .visuel-ex .schema-resp { flex: 1 1 auto; min-width: 0; margin: 0; }
}"""


def _motifs(p):
    """Motifs du schéma (identifiants préfixés : plusieurs schémas par page)."""
    return (f'<defs><pattern id="{p}-in" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="7" class="motif-trait"/></pattern>'
            f'<pattern id="{p}-tiens" width="7" height="7" patternUnits="userSpaceOnUse">'
            f'<circle cx="3.5" cy="3.5" r="1.3" class="motif-point"/></pattern></defs>')


def _fleche(x, y, angle):
    """Petite pointe de flèche centrée en (x, y), orientée selon angle (degrés, 0 = vers la droite)."""
    return f'<path class="fleche" d="M6 0 L-5 -5 L-5 5 Z" transform="translate({x:.1f} {y:.1f}) rotate({angle:.1f})"/>'


def _svg(ident, titre, largeur, hauteur, corps):
    return (f'<svg viewBox="0 0 {largeur} {hauteur}" role="img" aria-labelledby="{ident}-titre" focusable="false" '
            f'xmlns="http://www.w3.org/2000/svg"><title id="{ident}-titre">{e(titre)}</title>{corps}</svg>')


def _profil(ident, titre, phases, graduer=True):
    """Courbe du souffle (l'air dans les poumons) au fil du temps, phase par phase. phases : (genre, points, ligne 1,
    ligne 2), genre = in / tiens / out, points = [(durée, niveau 0-1), …] parcourus dans la phase."""
    import math
    x0, x1, haut, base = 14, 346, 26, 92
    total = sum(d for _, pts, _, _ in phases for d, _ in pts)
    ux = (x1 - x0) / total
    y = lambda n: base - n * (base - haut)
    corps, x, niveau = [_motifs(ident)], x0, 0.0
    trace, bornes = [f"M{x0} {base}"], [x0]
    for genre, pts, l1, l2 in phases:
        debut_x, debut_n, poly = x, niveau, [(x, y(niveau))]
        for d, n in pts:
            xa, ya = x, y(niveau)
            x += d * ux
            niveau = n
            poly.append((x, y(niveau)))
            trace.append(f"L{x:.1f} {y(niveau):.1f}")
            if d * ux > 18:  # flèche au milieu de chaque montée, palier ou descente
                ang = math.degrees(math.atan2(y(niveau) - ya, x - xa))
                corps.append(("F", (xa + x) / 2, (ya + y(niveau)) / 2, ang))
        aire = " ".join(f"{a:.1f},{b:.1f}" for a, b in poly) + f" {x:.1f},{base} {debut_x:.1f},{base}"
        remplissage = {"in": f"url(#{ident}-in)", "tiens": f"url(#{ident}-tiens)", "out": "none"}[genre]
        corps.insert(1, f'<polygon points="{aire}" fill="{remplissage}" stroke="none"/>')
        bornes.append(x)
    for b in bornes[1:-1]:
        corps.append(f'<line x1="{b:.1f}" y1="{haut - 8}" x2="{b:.1f}" y2="{base}" class="repere"/>')
    corps.append(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" class="fin"/>')
    if graduer:
        for i in range(int(round(total)) + 1):
            corps.append(f'<line x1="{x0 + i * ux:.1f}" y1="{base}" x2="{x0 + i * ux:.1f}" y2="{base + 5}" class="fin"/>')
    corps.append(f'<path class="trait" d="{" ".join(trace)}"/>')
    rendu = "".join(_fleche(c[1], c[2], c[3]) if isinstance(c, tuple) else c for c in corps)
    # Libellés des phases en HTML sous la courbe (lisibles à toutes les tailles), colonnes proportionnelles aux durées.
    colonnes = " ".join(f"{sum(d for d, _ in pts):g}fr" for _, pts, _, _ in phases)
    etiquettes = "".join(f"<span><strong>{e(l1)}</strong> {e(l2)}</span>" for _, _, l1, l2 in phases)
    return (_svg(ident, titre, 360, 100, rendu)
            + f'<div class="schema-etiquettes" style="grid-template-columns: {colonnes}">{etiquettes}</div>')


def _carre(ident, titre):
    """Respiration carrée : départ en bas à gauche, on monte (inspirer), on va à droite (retenir), on descend (expirer),
    on revient à gauche (retenir), dans le sens des aiguilles d'une montre."""
    g, d, h, b = 95, 185, 34, 124
    c = [_motifs(ident),
         f'<rect x="{g}" y="{h}" width="{d - g}" height="{b - h}" fill="none" stroke="none"/>',
         f'<line x1="{g}" y1="{b}" x2="{g}" y2="{h}" class="trait"/>',                                  # inspire : trait plein
         f'<line x1="{g}" y1="{h}" x2="{d}" y2="{h}" class="trait" stroke-dasharray="1 7"/>',           # retiens : pointillés
         f'<line x1="{d}" y1="{h}" x2="{d}" y2="{b}" class="trait" stroke-dasharray="10 6"/>',          # expire : tirets
         f'<line x1="{d}" y1="{b}" x2="{g}" y2="{b}" class="trait" stroke-dasharray="1 7"/>',           # retiens : pointillés
         _fleche(g, (h + b) / 2, -90), _fleche((g + d) / 2, h, 0), _fleche(d, (h + b) / 2, 90), _fleche((g + d) / 2, b, 180),
         f'<circle cx="{g}" cy="{b}" r="5" class="fleche"/>',
         f'<text x="{g - 8}" y="{b + 18}" text-anchor="end" font-size="13">départ</text>',
         f'<text x="{g - 12}" y="{(h + b) / 2 - 3}" text-anchor="end" font-size="15" class="fort">1. Inspire</text>',
         f'<text x="{g - 12}" y="{(h + b) / 2 + 14}" text-anchor="end" font-size="14">4 s</text>',
         f'<text x="{(g + d) / 2}" y="{h - 12}" text-anchor="middle" font-size="15"><tspan class="fort">2. Retiens</tspan> 4 s</text>',
         f'<text x="{d + 12}" y="{(h + b) / 2 - 3}" font-size="15" class="fort">3. Expire</text>',
         f'<text x="{d + 12}" y="{(h + b) / 2 + 14}" font-size="14">4 s</text>',
         f'<text x="{(g + d) / 2}" y="{b + 24}" text-anchor="middle" font-size="15"><tspan class="fort">4. Retiens</tspan> 4 s</text>']
    return _svg(ident, titre, 280, 160, "".join(c))


# nom -> (titre lu par les lecteurs d'écran, légende visible, dessin)
SCHEMAS = {
    "lente-4-6": ("Schéma de la respiration lente 4-6 : le souffle monte pendant 4 secondes d'inspiration, puis descend "
                  "pendant 6 secondes d'expiration, soit un cycle de 10 secondes.",
                  "Un cycle de 10 secondes : la courbe monte quand tu inspires, descend quand tu expires. À répéter pendant 5 minutes.",
                  lambda i: _profil(i, SCHEMAS["lente-4-6"][0], [
                      ("in", [(4, 1)], "Inspire", "4 s, par le nez"), ("out", [(6, 0)], "Expire", "6 s, sans forcer")])),
    "coherence-5-5": ("Schéma de la cohérence cardiaque 5-5 : le souffle monte pendant 5 secondes d'inspiration, puis "
                      "descend pendant 5 secondes d'expiration, de façon symétrique.",
                      "Un cycle de 10 secondes, montée et descente de même durée. À répéter pendant 5 minutes.",
                      lambda i: _profil(i, SCHEMAS["coherence-5-5"][0], [
                          ("in", [(5, 1)], "Inspire", "5 s, par le nez"), ("out", [(5, 0)], "Expire", "5 s, doucement")])),
    "soupir": ("Schéma du soupir physiologique : deux marches qui montent, une grande inspiration par le nez puis une petite "
               "inspiration en plus, suivies d'une longue pente qui descend, l'expiration lente par la bouche.",
               "Deux inspirations par le nez, la seconde plus courte, puis une longue expiration par la bouche. Les durées ne "
               "sont pas imposées.",
               lambda i: _profil(i, SCHEMAS["soupir"][0], [
                   ("in", [(3, 0.7)], "1. Inspire", "par le nez"),
                   ("in", [(1.2, 0.7), (1.6, 1)], "2. Encore", "un peu"),
                   ("out", [(6.5, 0)], "3. Expire", "lentement, par la bouche")], graduer=False)),
    "carree": ("Schéma de la respiration carrée : un carré parcouru dans le sens des aiguilles d'une montre, depuis le coin en "
               "bas à gauche ; côté gauche, inspire 4 secondes ; en haut, retiens 4 secondes ; côté droit, expire 4 secondes ; "
               "en bas, retiens 4 secondes.",
               "Un côté du carré toutes les 4 secondes, en suivant les flèches, puis on recommence.",
               lambda i: _carre(i, SCHEMAS["carree"][0])),
    "4-7-8": ("Schéma de la respiration 4-7-8 : le souffle monte pendant 4 temps d'inspiration par le nez, reste en haut "
              "pendant 7 temps où l'on retient son souffle, puis descend pendant 8 temps d'expiration par la bouche.",
              "Un cycle, après avoir vidé l'air une première fois. Les longueurs suivent les comptes 4, 7 et 8 : ce sont des "
              "temps, pas des secondes imposées.",
              lambda i: _profil(i, SCHEMAS["4-7-8"][0], [
                  ("in", [(4, 1)], "Inspire", "4 temps"), ("tiens", [(7, 1)], "Retiens", "7 temps"),
                  ("out", [(8, 0)], "Expire", "8 temps")])),
}

# Illustrations dessinées (Hugging Face, quota gratuit, graine 681678 ; registre : photos_utilisees_hors_historique.json).
# Réservées à la fiche respiration : jamais réutilisées ailleurs. nom -> (fichier dans contenu/img/exercices/, texte alternatif)
ILLUSTRATIONS_DOSSIER = os.path.join(RACINE, "contenu", "img", "exercices")
ILLUSTRATIONS = {
    "lente-4-6": ("respiration-lente-4-6-assise-main-sur-le-ventre.webp",
                  "Dessin à l'aquarelle d'une femme assise en tailleur, le dos droit, les yeux fermés, une main posée à plat "
                  "sur le ventre et l'autre sur le genou."),
    "coherence-5-5": ("coherence-cardiaque-assise-sur-une-chaise.webp",
                      "Dessin à l'aquarelle d'une femme assise sur une chaise, le dos droit, les épaules relâchées, les mains "
                      "posées sur les cuisses et les yeux fermés."),
    "soupir": ("soupir-physiologique-assise-expiration-par-la-bouche.webp",
               "Dessin à l'aquarelle d'une femme assise sur une chaise, vue de profil, les mains sur les cuisses, qui "
               "souffle lentement par la bouche ; quelques traits bleu pâle figurent l'air expiré."),
    "carree": ("respiration-carree-assise-au-bureau.webp",
               "Dessin à l'aquarelle d'une femme assise bien droite à son bureau, vue de profil, les mains posées devant "
               "son ordinateur portable, les yeux fermés le temps d'une pause."),
    "4-7-8": ("respiration-4-7-8-allongee-yeux-fermes.webp",
              "Dessin à l'aquarelle d'une femme allongée sur le dos dans un lit, la tête sur un oreiller, les bras le long "
              "du corps et les yeux fermés."),
}


def schema_html(nom, suffixe=""):
    titre, legende, dessin = SCHEMAS[nom]
    ident = f"schema-{nom}{suffixe}"
    return f'<figure class="schema-resp schema-{nom}">{dessin(ident)}<figcaption>{e(legende)}</figcaption></figure>'


def illustrations_pretes():
    """Les illustrations n'apparaissent que toutes ensemble (une par exercice de la fiche), sinon schémas seuls."""
    return set(ILLUSTRATIONS) == {"lente-4-6", "coherence-5-5", "soupir", "carree", "4-7-8"} and all(
        os.path.exists(os.path.join(ILLUSTRATIONS_DOSSIER, f)) for f, _ in ILLUSTRATIONS.values())


def visuel_html(nom):
    if nom not in ILLUSTRATIONS or not illustrations_pretes():
        return schema_html(nom)
    fichier, alt = ILLUSTRATIONS[nom]
    with Image.open(os.path.join(ILLUSTRATIONS_DOSSIER, fichier)) as im:
        l, h = im.size
    return (f'<div class="visuel-ex"><img src="/img/exercices/{fichier}" width="{l}" height="{h}" alt="{e(alt)}" '
            f'loading="lazy" decoding="async">{schema_html(nom)}</div>')


# Schémas des exercices décrits dans les articles (25/10/2026). Dictionnaire à part : SCHEMAS entre dans l'empreinte du PDF
# de la fiche respiration, qui ne doit pas changer quand on ajoute un schéma d'article. Même forme que SCHEMAS.
SCHEMAS_ARTICLES = {
    # Relaxation musculaire progressive (article /relaxation-jacobson/) : un groupe de muscles, contraction 3 à 5 s puis
    # relâchement 10 à 15 s (protocole de Xiao et al., 2020, source 8 de l'article), dessiné à 5 s puis 15 s.
    "jacobson": ("Schéma de la relaxation musculaire progressive : pour un groupe de muscles, la tension monte vite et reste "
                 "haute pendant 3 à 5 secondes de contraction, puis retombe et reste basse pendant 10 à 15 secondes de "
                 "relâchement, avant de passer au groupe suivant.",
                 "Un groupe de muscles à la fois : la courbe montre la tension, haute quand tu contractes, basse quand tu "
                 "relâches. Puis zone suivante, des pieds jusqu'au visage.",
                 lambda i: _profil(i, SCHEMAS_ARTICLES["jacobson"][0], [
                     ("in", [(0.6, 1), (4.4, 1)], "Contracte", "3 à 5 s"),
                     ("out", [(1.2, 0.12), (13.8, 0.12)], "Relâche", "10 à 15 s, plus longtemps")])),
}


def schema_article_html(nom):
    titre, legende, dessin = SCHEMAS_ARTICLES[nom]
    ident = f"schema-{nom}"
    return f'<figure class="schema-resp schema-{nom}">{dessin(ident)}<figcaption>{e(legende)}</figcaption></figure>'


def remplacer_schemas(corps_html):
    """Lignes {{SCHEMA:nom}} et {{VISUEL:nom}} d'un texte de page → figures (voir SCHEMAS et SCHEMAS_ARTICLES)."""
    corps_html = re.sub(r"<p>\{\{SCHEMA:([\w-]+)\}\}</p>", lambda m: schema_article_html(m.group(1))
                        if m.group(1) in SCHEMAS_ARTICLES else schema_html(m.group(1)), corps_html)
    return re.sub(r"<p>\{\{VISUEL:([\w-]+)\}\}</p>", lambda m: visuel_html(m.group(1)), corps_html)


def copier_illustrations():
    if os.path.isdir(ILLUSTRATIONS_DOSSIER):
        cible = os.path.join(SORTIE, "img", "exercices")
        os.makedirs(cible, exist_ok=True)
        for f in os.listdir(ILLUSTRATIONS_DOSSIER):
            shutil.copy(os.path.join(ILLUSTRATIONS_DOSSIER, f), os.path.join(cible, f))


EXERCICES_HTML = """<div class="exercice" id="exercice">
<!-- Audit du 13/10/2026 : le cercle et « Commencer » d'abord (réglages par défaut déjà choisis), les réglages ensuite. -->
<div class="ex-scene"><div class="ex-cercle" aria-hidden="true"></div>
<div class="ex-texte"><p class="ex-etape" role="status">Prêt</p><p class="ex-compte" aria-hidden="true"></p></div></div>
<div class="ex-barre" aria-hidden="true"><span></span></div>
<p class="ex-statut" role="status" hidden></p>
<p class="ex-infos"><span class="ex-rythme">Inspire 5 s · expire 5 s</span> · reste <span class="ex-reste">5:00</span></p>
<button type="button" class="ex-lancer bouton">Commencer</button>
<p class="ex-reglages">Réglages</p>
<div class="ex-choix" role="group" aria-label="Choisis ton exercice">
<button type="button" data-motif="coherence" aria-pressed="true">Cohérence cardiaque<small>5 s · 5 s</small></button>
<button type="button" data-motif="carree" aria-pressed="false">Respiration carrée<small>4 · 4 · 4 · 4</small></button>
<button type="button" data-motif="478" aria-pressed="false">Respiration 4-7-8<small>4 · 7 · 8</small></button>
</div>
<div class="ex-choix ex-duree" role="group" aria-label="Durée de l'exercice">
<button type="button" data-minutes="1" aria-pressed="false">1 min</button>
<button type="button" data-minutes="3" aria-pressed="false">3 min</button>
<button type="button" data-minutes="5" aria-pressed="true">5 min</button>
</div>
<div class="ex-choix ex-son" role="group" aria-label="Son pendant l'exercice">
<button type="button" data-son="bols" aria-pressed="true">Bols chantants</button>
<button type="button" data-son="musique" aria-pressed="false">Bols et musique</button>
<button type="button" data-son="aucun" aria-pressed="false">Sans son</button>
</div>
<p class="ex-note">Avec le son, tu peux fermer les yeux : un bol clair pour inspirer, un bol plus grave pour expirer, un petit bol discret pour retenir. Respire sans forcer ; si la tête te tourne, reprends ta respiration habituelle. Le minuteur ne garde rien en mémoire.</p>
<p class="credit-audio">Bols chantants : enregistrements de steffcaffrey, dersinnsspace, Truthiswithin et itinerantmonk108 (<a href="https://freesound.org/">Freesound</a>), dans le domaine public (<a href="https://creativecommons.org/publicdomain/zero/1.0/deed.fr">CC0</a>). Musique : « <span lang="en">Deep Relaxation</span> », Kevin MacLeod (<a href="https://incompetech.com/">incompetech.com</a>), sous licence <a href="https://creativecommons.org/licenses/by/4.0/deed.fr">Creative Commons Attribution 4.0</a> ; extrait mis en forme (fondus) par Clarté Mentale.</p>
</div>"""


def construire_exercices():
    dossier = os.path.join(RACINE, "contenu", "exercices")
    css = open(os.path.join(dossier, "exercices.css"), encoding="utf-8").read()
    js = open(os.path.join(dossier, "exercices.js"), encoding="utf-8").read()
    bols = json.load(open(os.path.join(RACINE, "outils", "bols-minuteur.json"), encoding="utf-8"))
    js = js.replace("/*@BOLS*/null", json.dumps(bols, separators=(",", ":")))  # positions des bols (audios_respiration.py)
    return construire_page_outil("exercices-respiration.md", "/exercices-respiration/", "Exercices de respiration",
                                 {"{{EXERCICES}}": EXERCICES_HTML}, "4 minutes de lecture", tete=f"<style>{css}</style>", script=js)


def construire_glossaire():
    """Glossaire : un intertitre par terme (ancre pour y renvoyer), données structurées DefinedTermSet."""
    corps = lire_entete(os.path.join(RACINE, "contenu", "pages", "glossaire.md"))[1].split("## Sources", 1)[0]
    termes = re.findall(r"^## +(.+?)\s*\n+(.+?)(?:\n\n|\Z)", corps, flags=re.M | re.S)
    jeu = {"@context": "https://schema.org", "@type": "DefinedTermSet", "@id": URL + "/glossaire/#termes",
           "name": "Glossaire du stress, du sommeil et du système nerveux", "inLanguage": SITE["langue"],
           "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "inDefinedTermSet": URL + "/glossaire/#termes",
                               "url": f"{URL}/glossaire/#{slugify_unicode(t, '-')}",
                               "description": re.sub(r"\s*\[[\d, ]+\]", "", texte_brut(md(d))).strip()} for t, d in termes]}
    return construire_page_outil("glossaire.md", "/glossaire/", "Glossaire", {}, f"{len(termes)} définitions", schemas_en_plus=(jeu,))


def construire_faq():
    """Questions fréquentes sur le site : groupes (##) de questions (###), sources numérotées, données FAQPage."""
    entete, corps = lire_entete(os.path.join(RACINE, "contenu", "pages", "questions-frequentes.md"))
    corps, bloc_sources = corps.split("## Sources", 1)
    sources = [(a.strip(), b.strip()) for a, b in re.findall(r"^\s*\d+\.\s*\[(.+?)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", bloc_sources, flags=re.M)]
    nb = len(sources)
    intro, *groupes = re.split(r"^## +", corps, flags=re.M)
    toutes, sections = [], ""
    for g in groupes:
        titre, texte = g.split("\n", 1)
        items = re.findall(r"^### +(.+?)\s*\n(.*?)(?=^### |\Z)", texte, flags=re.M | re.S)
        toutes += items
        sections += (f'<section class="faq"><h2 id="{slugify_unicode(titre.strip(), "-")}">{e(titre.strip())}</h2>'
                     + "".join(f"<h3>{e(q)}</h3>{appels_de_source(md(r), nb)}" for q, r in items) + "</section>")
    nav_html, schema_ariane = ariane([("Accueil", "/"), ("Questions fréquentes", None)])
    contenu = f"""<div class="etroit">{nav_html}
<h1>{e(entete['titre'])}</h1>
{appels_de_source(md(intro), nb).replace("<p>", '<p class="chapo">', 1)}
{sections}
{liste_sources(sources, "la page")}
<p class="avertissement">Ces réponses donnent des repères de bien-être, pas un avis médical. Si tes symptômes durent, s'aggravent ou t'inquiètent, parles-en à ton médecin.</p>
{URGENCE_HTML}
</div>"""
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": texte_brut(md(r))}} for q, r in toutes]}
    ecrire("questions-frequentes/index.html", page(entete["titre_seo"], entete["description"], "/questions-frequentes/", contenu,
                                                   [schema, schema_ariane]))


def echelle_journal(cle, titre, libelles):
    boutons = "".join(f'<button type="button" data-valeur="{i + 1}" aria-pressed="false">{i + 1}<small>{l}</small></button>'
                      for i, l in enumerate(libelles))
    return (f'<div class="jr-ligne" role="group" aria-labelledby="jr-l-{cle}"><span id="jr-l-{cle}">{titre}</span>'
            f'<div class="jr-echelle" data-echelle="{cle}">{boutons}</div></div>')


JOURNAL_HTML = ('<div class="journal" id="journal">\n<p class="jr-message" role="status" hidden></p>\n'
                '<p class="jr-consigne">Le jour, l\'humeur, le stress et la nuit sont obligatoires ; le mot sur ta journée est facultatif.</p>\n'
                '<div class="jr-ligne"><label for="jr-date">Jour</label><input type="date" id="jr-date" aria-required="true"></div>\n'
                + echelle_journal("h", "Mon humeur", ["Très difficile", "Difficile", "Moyenne", "Bonne", "Très bonne"]) + "\n"
                + echelle_journal("t", "Mon stress", ["Très calme", "Calme", "Moyen", "Tendu", "Très tendu"]) + "\n"
                + echelle_journal("s", "Ma dernière nuit", ["Très mauvaise", "Mauvaise", "Moyenne", "Bonne", "Très bonne"]) + "\n"
                '<div class="jr-ligne"><label for="jr-note">Un mot sur ta journée (facultatif)</label>'
                '<textarea id="jr-note" maxlength="300" placeholder="Ex. : réunion tendue, marche le soir, endormie vite"></textarea></div>\n'
                '<div class="jr-actions"><button type="button" class="bouton jr-enregistrer">Enregistrer la note</button></div>\n'
                '<p class="jr-repere" hidden>Ces deux dernières semaines, tu as noté ton humeur « difficile » ou « très difficile » presque '
                'à chaque fois. Ce n\'est pas un diagnostic, mais une humeur triste presque tous les jours depuis au moins deux semaines '
                'mérite d\'en parler à ton médecin sans attendre. Pensées suicidaires : <a href="tel:3114">3114</a>, gratuit, 24 h/24. '
                '<a href="/ressources-urgence/">Toutes les ressources d\'urgence</a></p>\n'
                '<div class="jr-courbe"></div>\n<div class="jr-liste"></div>\n'
                '<div class="jr-actions"><button type="button" class="jr-secondaire jr-exporter">Enregistrer une copie</button>'
                '<button type="button" class="jr-secondaire jr-importer">Reprendre une copie</button>'
                '<input type="file" id="jr-fichier" accept="application/json,.json" hidden>'
                '<button type="button" class="jr-secondaire jr-effacer">Tout effacer</button></div>\n'
                '<p class="jr-confidentialite">Tes notes restent sur cet appareil : rien n\'est envoyé, ni à l\'éditeur du site ni à personne.</p>\n</div>')


def construire_journal():
    dossier = os.path.join(RACINE, "contenu", "journal")
    css = open(os.path.join(dossier, "journal.css"), encoding="utf-8").read()
    js = open(os.path.join(dossier, "journal.js"), encoding="utf-8").read()
    return construire_page_outil("journal-humeur.md", "/journal-humeur/", "Journal d'humeur", {"{{JOURNAL}}": JOURNAL_HTML},
                                 "outil gratuit et privé", tete=f"<style>{css}</style>", script=js)


def construire_recherche():
    js = open(os.path.join(RACINE, "contenu", "recherche", "recherche.js"), encoding="utf-8").read()
    nav_html, schema_ariane = ariane([("Accueil", "/"), ("Rechercher", None)])
    contenu = f"""<div class="etroit">{nav_html}
<h1>Rechercher sur le site</h1>
<form class="recherche-form" id="form-recherche" role="search" action="/recherche/" method="get">
<label class="lecteur-ecran" for="q">Mots à rechercher</label>
<input type="search" id="q" name="q" placeholder="Ex. : cortisol, réveil la nuit" autocomplete="off" enterkeyhint="search">
<button class="bouton" type="submit">Rechercher</button>
</form>
<p class="recherche-etat" id="recherche-etat" role="status"></p>
<ol class="recherche-resultats" id="recherche-resultats"></ol>
<noscript><p>La recherche a besoin de JavaScript. Tu peux retrouver tous les sujets sur la page <a href="/articles/">Articles</a> et dans le <a href="/glossaire/">glossaire</a>.</p></noscript>
<p>Tu peux aussi parcourir <a href="/articles/">tous les articles</a>, le <a href="/glossaire/">glossaire</a> ou les <a href="/questions-frequentes/">questions fréquentes</a>.</p>
</div>
<script>{js}</script>"""
    html_r = page(f"Rechercher sur le site | {SITE['nom']}", "Rechercher dans les articles, les outils et le glossaire de Clarté Mentale.",
                  "/recherche/", contenu, [schema_ariane], nav="/recherche/")
    ecrire("recherche/index.html", html_r.replace('content="index, follow', 'content="noindex, follow'))


def construire_index_recherche(articles):
    """Index de la recherche interne (/recherche/index.json) : titre, description, intertitres et texte de chaque page,
    plus chaque terme du glossaire. Le texte des sources, des offres et de la navigation n'est pas indexé."""
    slugs = {a["slug"] for a in articles}
    themes = {th["slug"] for th in SITE.get("themes", {}).values()}
    outils = {"test-stress-anxiete", "respiration-guidee", "exercices-respiration", "fiche-respiration", "journal-humeur",
              "ressources-urgence", "ressources-libres", "videos"}
    entrees = []
    for chemin in sorted(glob.glob(os.path.join(SORTIE, "**", "index.html"), recursive=True)):
        rel = "/" + os.path.relpath(os.path.dirname(chemin), SORTIE).replace(os.sep, "/") + "/"
        rel = "/" if rel == "/./" else rel
        if rel == "/recherche/":
            continue
        t = open(chemin, encoding="utf-8").read()
        m = re.search(r"<main[^>]*>(.*?)</main>", t, flags=re.S)
        if not m:
            continue
        corps = re.sub(r"(?is)<(script|style|nav|aside|form|noscript)\b.*?</\1>", " ", m.group(1))
        corps = re.sub(r'(?is)<section class="sources".*?</section>', " ", corps)
        corps = re.sub(r'(?is)<h1\b.*?</h1>|<p class="(?:meta|bilan-sources|avertissement|urgence)".*?</p>', " ", corps)
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, flags=re.S)
        desc = re.search(r'<meta name="description" content="([^"]*)"', t)
        cle = rel.strip("/")
        entrees.append({"u": rel, "t": re.sub(r"\s+", " ", texte_brut(h1.group(1))).strip() if h1 else SITE["nom"],
                        "d": html.unescape(desc.group(1)) if desc else "",
                        "h": [re.sub(r"\s+", " ", texte_brut(x)).strip() for x in re.findall(r"<h2[^>]*>(.*?)</h2>", corps, flags=re.S)][:24],
                        "x": re.sub(r"\s+", " ", texte_brut(corps)).strip()[:7000],
                        "k": "Article" if cle in slugs else "Thème" if cle in themes else "Outil" if cle in outils else "Accueil" if rel == "/" else "Page"})
    corps_g = lire_entete(os.path.join(RACINE, "contenu", "pages", "glossaire.md"))[1].split("## Sources", 1)[0]
    for terme, definition in re.findall(r"^## +(.+?)\s*\n+(.+?)(?:\n\n|\Z)", corps_g, flags=re.M | re.S):
        texte = re.sub(r"\s*\[[\d, ]+\]", "", texte_brut(md(definition))).strip()
        entrees.append({"u": f"/glossaire/#{slugify_unicode(terme, '-')}", "t": terme, "d": texte, "h": [], "x": texte, "k": "Glossaire"})
    ecrire("recherche/index.json", json.dumps(entrees, ensure_ascii=False, separators=(",", ":")))
    return len(entrees)


def construire_urgences():
    return construire_page_outil("ressources-urgence.md", "/ressources-urgence/", "Ressources d'urgence", {}, "2 minutes de lecture")


def construire_test(articles):
    return construire_page_outil("test-stress-anxiete.md", "/test-stress-anxiete/", "Test stress et anxiété",
                                 {"{{TEST}}": instrument_test()}, "2 minutes", tete=f"<style>{css_test()}</style>",
                                 script=script_test(articles))


# ---------------------------------------------------------------- audios de respiration guidée

AUDIOS = [  # (minutes, moment conseillé) ; fichiers produits par outils/audios_respiration.py
    (3, "une pause dans la journée"),
    (5, "le soir, avant de te coucher"),
    (10, "au lit, pour t'endormir"),
]
DEBUT_CYCLES = 8  # secondes d'introduction avant la première inspiration (voir audios_respiration.py)
SCRIPT_AUDIO = """(function () {
  /* Affiche la phase (inspire / expire) d'après la position de lecture : 8 s d'introduction, puis des cycles de 10 s. */
  document.querySelectorAll(".audio").forEach(function (bloc) {
    var a = bloc.querySelector("audio"), p = bloc.querySelector(".phase"), fin = Number(bloc.dataset.cycles) * 10 + 8;
    function maj() {
      var t = a.currentTime;
      if (a.paused && t === 0) { p.textContent = "Appuie sur lecture, puis ferme les yeux si tu veux."; return; }
      if (t < 8) { p.textContent = "Installe-toi…"; return; }
      if (t >= fin) { p.textContent = "Reste au calme encore un instant."; return; }
      var c = (t - 8) % 10;
      p.textContent = c < 4 ? "Inspire… (4 s)" : "Expire… (6 s)";
    }
    ["timeupdate", "play", "pause", "seeked", "ended"].forEach(function (ev) { a.addEventListener(ev, maj); });
    /* Une seule piste à la fois. */
    a.addEventListener("play", function () { document.querySelectorAll(".audio audio").forEach(function (b) { if (b !== a) b.pause(); }); });
  });
})();"""


def lecteurs_audio():
    blocs = []
    for minutes, moment in AUDIOS:
        nom = f"respiration-4-6-{minutes}-min.mp3"
        taille = os.path.getsize(os.path.join(RACINE, "contenu", "audio", nom)) / 1e6
        cycles = minutes * 6
        # Transcription (RGAA 4.1) : l'audio n'a pas de voix, son déroulé complet est décrit en texte.
        adoucis = " Dans le dernier tiers, les bols deviennent plus doux." if minutes == 10 else ""
        transcription = (f"{minutes} minutes de respiration guidée, sans voix. Pendant les {DEBUT_CYCLES} premières secondes, la musique de détente "
                         f"(piano, harpe et synthétiseur doux) joue seule. Viennent ensuite {cycles} respirations de 10 secondes : "
                         f"un bol chantant clair marque le début de l'inspiration (4 secondes), puis un bol plus grave le début "
                         f"de l'expiration (6 secondes).{adoucis} À la fin, la musique s'éteint en fondu et un dernier bol résonne longuement.")
        blocs.append(f'<figure class="audio" data-cycles="{cycles}"><figcaption><span><strong>{minutes} minutes</strong> · {e(moment)}</span>'
                     f'<span class="nb">{cycles} respirations</span></figcaption>'
                     f'<audio controls preload="none" src="/audio/{nom}" aria-label="Respiration guidée 4-6, {minutes} minutes"></audio>'
                     f'<p class="phase">Appuie sur lecture, puis ferme les yeux si tu veux.</p>'
                     f'<details class="transcription"><summary>Transcription de l\'audio de {minutes} minutes</summary><p>{e(transcription)}</p></details>'
                     f'<a href="/audio/{nom}" download>Télécharger (MP3, {f"{taille:.1f}".replace(".", ",")} Mo)</a></figure>')
    credit = ('<p class="credit-audio">Musique : « <span lang="en">Deep Relaxation</span> », Kevin MacLeod '
              '(<a href="https://incompetech.com/">incompetech.com</a>), sous licence '
              '<a href="https://creativecommons.org/licenses/by/4.0/deed.fr">Creative Commons Attribution 4.0</a> ; '
              'extrait mixé avec des repères de respiration par Clarté Mentale.</p>')
    return '<div class="audios">' + "".join(blocs) + credit + "</div>"


def construire_respiration():
    objets = [{"@context": "https://schema.org", "@type": "AudioObject", "name": f"Respiration guidée 4-6 — {m} minutes",
               "description": f"Respiration lente guidée sur une musique de détente, sans voix : inspirer 4 secondes, expirer 6 secondes, {m * 6} respirations.",
               "contentUrl": f"{URL}/audio/respiration-4-6-{m}-min.mp3", "encodingFormat": "audio/mpeg",
               "duration": f"PT{m}M22S", "inLanguage": SITE["langue"], "isAccessibleForFree": True,
               "creator": {"@id": URL + "/#organisation"},
               "contributor": {"@type": "Person", "name": "Kevin MacLeod", "url": "https://incompetech.com/"},
               "license": "https://creativecommons.org/licenses/by/4.0/"} for m, _ in AUDIOS]
    return construire_page_outil("respiration-guidee.md", "/respiration-guidee/", "Respiration guidée",
                                 {"{{AUDIOS}}": lecteurs_audio()}, "3 à 10 minutes", script=SCRIPT_AUDIO,
                                 schemas_en_plus=objets)


# ---------------------------------------------------------------- fiche à imprimer (21/10/2026)

# Outil gratuit et neutre que les universités et associations peuvent citer : aucune offre (ni guide, ni formation)
# sur la page ni dans le PDF. Le PDF est fabriqué à partir de la page par outils/fiche_pdf.js (Chromium, A4).
FICHE_DOSSIER = os.path.join(RACINE, "contenu", "fiche")
FICHE_PDF = os.path.join(FICHE_DOSSIER, "fiche-respiration.pdf")
FICHE_EMPREINTE = os.path.join(FICHE_DOSSIER, "fiche-respiration.empreinte")
SCRIPT_FICHE = """(function () {
  /* Bouton « Imprimer » ; à l'impression, la liste des sources (repliée à l'écran) est dépliée. */
  var b = document.getElementById("imprimer");
  if (b) b.addEventListener("click", function () { window.print(); });
  window.addEventListener("beforeprint", function () { document.querySelectorAll("details").forEach(function (d) { d.open = true; }); });
})();"""


def empreinte_fiche():
    """Ce qui change le PDF : le texte de la fiche, sa feuille de style, le style du site, le script et ce gabarit."""
    h = hashlib.sha1()
    for f in (os.path.join(RACINE, "contenu", "pages", "fiche-respiration.md"), os.path.join(FICHE_DOSSIER, "fiche.css"),
              os.path.join(RACINE, "contenu", "style.css"), os.path.join(RACINE, "outils", "fiche_pdf.js")):
        contenu = open(f, "rb").read()
        if f.endswith("/pages/fiche-respiration.md"):
            # Le repère de navigation ajouté pour l'écran est masqué à l'impression.
            contenu = re.sub(rb'<section class="fiche-partage" aria-labelledby="support-fiche">.*?</section>\n\n', b"", contenu, count=1, flags=re.S)
        h.update(contenu)
    h.update(inspect.getsource(construire_fiche).encode("utf-8"))
    for f in (_profil, _carre, _motifs, _fleche, schema_html, visuel_html):  # schémas et illustrations (22/10/2026)
        h.update(inspect.getsource(f).encode("utf-8"))
    h.update((SCHEMA_CSS + json.dumps(ILLUSTRATIONS, ensure_ascii=False)
              + json.dumps({n: s[:2] for n, s in SCHEMAS.items()}, ensure_ascii=False)).encode("utf-8"))
    for f in sorted(glob.glob(os.path.join(ILLUSTRATIONS_DOSSIER, "*"))):
        h.update(open(f, "rb").read())
    return h.hexdigest()


def construire_fiche():
    css = open(os.path.join(FICHE_DOSSIER, "fiche.css"), encoding="utf-8").read()
    if os.path.exists(FICHE_PDF):
        ko = os.path.getsize(FICHE_PDF) / 1024
        pages = len(re.findall(rb"/Type\s*/Page[^s]", open(FICHE_PDF, "rb").read()))
        poids = f"PDF, {pages} pages, {ko:.0f} Ko" if pages > 1 else f"PDF, {ko:.0f} Ko"
    else:
        poids, pages = "PDF", 3
    boutons = (f'<div class="fiche-actions"><a class="bouton" href="/fiche-respiration/fiche-respiration.pdf" download>'
               f'Télécharger la fiche ({poids})</a>'
               '<button type="button" class="fiche-second" id="imprimer">Imprimer</button></div>'
               '<p class="fiche-partage">Tu peux mettre un lien vers cette page ou vers le PDF depuis ton site. '
               "L'adresse à donner : www.contactapaisement-mental.fr/fiche-respiration/</p>"
               '<p class="fiche-adresse">Fiche gratuite à imprimer et à partager : '
               'www.contactapaisement-mental.fr/fiche-respiration/</p>')

    def cadres(corps):
        # Un cadre par exercice (titres « 1. … » à « 5. … ») et pour « Quand consulter ? », chacun d'un seul tenant à
        # l'impression.
        def cadre(m):
            ident = re.search(r'id="([^"]+)"', m.group(1)).group(1)
            return f'<section class="fiche-ex" aria-labelledby="{ident}">{m.group(1)}</section>'
        corps = re.sub(r'(<h2 id="(?:\d-[^"]*|quand-consulter)">.*?)(?=<h2 |\Z)', cadre, corps, flags=re.S)
        # Les cinq cadres dans un même bloc : deux colonnes à l'impression.
        corps = re.sub(r'(<section class="fiche-ex".*</section>)', r'<div class="fiche-exercices">\1</div>', corps, count=1, flags=re.S)
        return corps.replace("<p>Pour aller plus loin", '<p class="fiche-plus">Pour aller plus loin')

    return construire_page_outil("fiche-respiration.md", "/fiche-respiration/", "Fiche respiration",
                                 {"{{BOUTONS}}": boutons}, f"Fiche de {pages} pages à imprimer", tete=f"<style>{css}</style>",
                                 script=SCRIPT_FICHE, sans_guide=True, apres=cadres)


def maj_pdf_fiche():
    """Refait le PDF si la fiche a changé (empreinte), puis le copie dans le site. Sans Node ni Chromium, garde le PDF
    versionné et prévient."""
    a_jour = (os.path.exists(FICHE_PDF) and os.path.exists(FICHE_EMPREINTE)
              and open(FICHE_EMPREINTE, encoding="utf-8").read().strip() == empreinte_fiche())
    if not a_jour:
        try:
            subprocess.run(["node", os.path.join(RACINE, "outils", "fiche_pdf.js")], check=True)
            open(FICHE_EMPREINTE, "w", encoding="utf-8").write(empreinte_fiche() + "\n")
            construire_fiche()  # poids et nombre de pages du PDF à jour sur le bouton
        except (OSError, subprocess.CalledProcessError) as erreur:
            print(f"ATTENTION : PDF de la fiche respiration pas refait ({erreur}). Lancer node site/outils/fiche_pdf.js.")
    if os.path.exists(FICHE_PDF):
        shutil.copy(FICHE_PDF, os.path.join(SORTIE, "fiche-respiration", "fiche-respiration.pdf"))


def construire_page_fixe(nom_fichier, chemin, nav=""):
    entete, corps = lire_entete(os.path.join(RACINE, "contenu", "pages", nom_fichier))
    nav_html, schema_ariane = ariane([("Accueil", "/"), (entete["titre"], None)])
    corps_html = md(corps)
    if chemin == "/a-propos/":
        corps_html = re.sub(r"(<h2>Qui écrit[^<]*</h2>)", lambda m: m.group(1) + avatar(112, "portrait"), corps_html, count=1)
    # Ancres sur les intertitres : on peut renvoyer vers une partie précise (ex. la relecture dans la méthode).
    corps_html = re.sub(r"<h2>(.*?)</h2>", lambda m: f'<h2 id="{slugify_unicode(texte_brut(m.group(1)), "-")}">{m.group(1)}</h2>', corps_html)
    contenu = f'<div class="etroit">{nav_html}<h1>{e(entete["titre"])}</h1>{corps_html}</div>'
    schemas = [schema_ariane]
    if chemin == "/a-propos/":
        schemas.append({"@context": "https://schema.org", "@type": "AboutPage", "url": URL + chemin,
                        "mainEntity": {**auteur(), "description": SITE["description"],
                                       "knowsAbout": ["stress", "cortisol", "sommeil", "système nerveux", "charge mentale"]}})
    ecrire(chemin.strip("/") + "/index.html",
           page(entete.get("titre_seo") or entete["titre"], entete["description"], chemin, contenu, schemas, nav=nav))


def videos_publiees():
    """Vidéos de la chaîne YouTube à montrer sur /videos/ : fiches videos_youtube/<slug>/plan.json qui ont un champ
    « lien » (adresse YouTube vérifiée de la vidéo en ligne), de la plus récente à la plus ancienne (29/10/2026)."""
    out = []
    for chemin in sorted(glob.glob(os.path.join(DEPOT, "videos_youtube", "*", "plan.json"))):
        p = json.load(open(chemin, encoding="utf-8"))
        y = p.get("youtube", {})
        if not p.get("lien") or not y.get("titre"):
            continue
        dossier = os.path.dirname(chemin)
        mini = next((os.path.join(dossier, n) for n in ("miniature.jpg", "miniature-youtube.jpg")
                     if os.path.exists(os.path.join(dossier, n))), None)
        out.append({"slug": p["slug"], "titre": y["titre"], "resume": y.get("accroche", ""), "lien": p["lien"],
                    "article": p.get("article"), "duree": p.get("duree_totale_min"), "miniature": mini,
                    "publication": p.get("publication_prevue", "")})
    return sorted(out, key=lambda v: v["publication"], reverse=True)


def construire_videos():
    """Page /videos/ : les relaxations de la chaîne YouTube, miniature et lien (aucun lecteur intégré, donc aucun
    cookie YouTube sur le site), avec l'article sourcé de chaque vidéo (écosystème site-Pinterest-YouTube)."""
    from zoneinfo import ZoneInfo
    maintenant = datetime.datetime.now(datetime.timezone.utc)
    os.makedirs(os.path.join(SORTIE, "img", "videos"), exist_ok=True)
    cartes = []
    for v in videos_publiees():
        img = ""
        if v["miniature"]:
            im = Image.open(v["miniature"]).convert("RGB")
            im = ImageOps.fit(im, (640, 360), Image.LANCZOS)
            im.save(os.path.join(SORTIE, "img", "videos", v["slug"] + ".webp"), quality=82)
            img = f'<img src="/img/videos/{v["slug"]}.webp" width="640" height="360" alt="" loading="lazy" decoding="async">'
        meta = f'{v["duree"]} min' if v["duree"] and v["duree"] < 60 else "1 h"
        meta += " · voix douce, puis musique calme"
        try:
            quand = datetime.datetime.fromisoformat(v["publication"].replace("Z", "+00:00"))
        except ValueError:
            quand = None
        if quand and quand > maintenant:
            q = quand.astimezone(ZoneInfo("Europe/Paris"))
            meta += f" · en ligne le {q.day} {MOIS[q.month - 1]} à {q.hour} h"
        article = (f'<p><a href="{e(v["article"])}">Lire l\'article sourcé</a></p>' if v["article"] else "")
        cartes.append(f"""<li><article class="carte video">{img}<div class="corps">
<h2>{e(v["titre"])}</h2>
<p class="carte-meta">{e(meta)}</p>
<p class="resume">{e(v["resume"])}</p>
<p><a href="{e(v["lien"])}" rel="noopener" target="_blank">Regarder sur YouTube<span class="lecteur-ecran"> (nouvelle fenêtre)</span></a></p>
{article}</div></article></li>""")
    nav_html, schema_ariane = ariane([("Accueil", "/"), ("Vidéos", None)])
    contenu = f"""<div class="large">{nav_html}
<h1>Relaxations guidées en vidéo</h1>
<p class="chapo">Pour les soirs où lire ne suffit pas, voici des relaxations à écouter allongé : une voix douce te guide, puis une musique calme continue jusqu'au sommeil. Elles sont gratuites, sur ma <a href="{e(SITE["youtube"])}">chaîne YouTube</a>.</p>
<ul class="grille" role="list">{"".join(cartes)}</ul>
<h2>Si tu veux suivre sans regarder l’écran</h2>
<p>Chaque vidéo reprend une méthode expliquée, sources à l'appui, dans un article du site. Pour essayer une consigne écrite plutôt qu’une vidéo, ouvre la <a href="/fiche-respiration/">fiche des exercices à imprimer</a>. Pour respirer sans écran, les <a href="/respiration-guidee/">audios de respiration guidée</a> se téléchargent gratuitement.</p>
<p class="avertissement">À écouter allongé, au calme, jamais en conduisant. Ces vidéos ne remplacent pas un avis médical : si tes difficultés de sommeil durent ou pèsent sur tes journées, parles-en à ton médecin. Je ne suis pas professionnel de santé.</p>
</div>"""
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Relaxations guidées en vidéo",
              "url": URL + "/videos/", "inLanguage": SITE["langue"],
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": v["lien"], "name": v["titre"]}
                  for i, v in enumerate(videos_publiees())]}}
    ecrire("videos/index.html", page(f"Relaxations guidées en vidéo pour dormir | {SITE['nom']}",
                                     "Relaxations guidées pour s'endormir, en vidéo et gratuites : une voix douce, puis une musique calme jusqu'au sommeil. Chaque méthode a son article sourcé.",
                                     "/videos/", contenu, [schema, schema_ariane]))


def construire_404():
    contenu = """<div class="etroit"><h1>Page introuvable</h1>
<p>Cette page n'existe pas ou a changé d'adresse.</p>
<p><a class="bouton" href="/articles/">Voir tous les articles</a></p></div>"""
    html_404 = page(f"Page introuvable | {SITE['nom']}", "Cette page n'existe pas.", "/404.html", contenu)
    ecrire("404.html", html_404.replace('content="index, follow', 'content="noindex, follow'))


# ---------------------------------------------------------------- fichiers techniques

def ecrire(rel, contenu, mode="w"):
    chemin = os.path.join(SORTIE, rel)
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, mode, encoding="utf-8") as f:
        f.write(contenu)


DATES_CONTENU = os.path.join(RACINE, "outils", "dates-contenu.json")


def empreinte_contenu(chemin):
    """Empreinte de ce que la page dit et relie : zone <main> et données structurées, sans l'en-tête ni le pied
    de page (communs à toutes les pages). Un changement de menu ne date donc pas toutes les pages du jour."""
    s = open(chemin, encoding="utf-8").read()
    m = re.search(r"<main.*?</main>", s, re.S)
    zone = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", m.group(0) if m else s, flags=re.S)
    # Texte, adresses des liens et des images, données structurées : le balisage seul (classes, attributs) ne compte pas.
    texte = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", zone))).strip()
    adresses = " ".join(re.findall(r'(?:href|src)="([^"]*)"', zone))
    ld = "".join(re.findall(r'<script type="application/ld\+json">.*?</script>', s, re.S))
    # Profils de l'éditeur (Pinterest, YouTube…) : communs à toutes les pages, comme le pied de page.
    ld = re.sub(r'"sameAs":\s*\[[^\]]*\],?', "", ld)
    return hashlib.sha1((texte + "\n" + adresses + "\n" + re.sub(r"\s+", " ", ld)).encode("utf-8")).hexdigest()[:16]


def dates_contenu(chemins):
    """Date de dernière modification réelle de chaque page (pour le plan du site) : la date du jour quand le
    contenu principal a changé depuis la dernière construction, sinon la date gardée dans
    outils/dates-contenu.json (registre à committer avec le reste après chaque publication)."""
    try:
        registre = json.load(open(DATES_CONTENU, encoding="utf-8"))
    except FileNotFoundError:
        registre = {}
    aujourdhui = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    nouveau = {}
    for p in chemins:
        emp = empreinte_contenu(os.path.join(SORTIE, p.strip("/"), "index.html") if p != "/" else os.path.join(SORTIE, "index.html"))
        ancien = registre.get(p)
        nouveau[p] = ancien if ancien and ancien["empreinte"] == emp else {"empreinte": emp, "date": aujourdhui}
    if nouveau != registre:
        with open(DATES_CONTENU, "w", encoding="utf-8") as f:
            json.dump(nouveau, f, ensure_ascii=False, indent=1, sort_keys=True)
            f.write("\n")
    return {p: v["date"] for p, v in nouveau.items()}


def md_brut(t):
    """Balises gardées dans le markdown (citations <q>, mots anglais <em lang="en">) remises en texte brut (llms-full.txt)."""
    return re.sub(r'<em lang="en">(.*?)</em>', r"*\1*", re.sub(r"<q>(.*?)</q>", r"« \1 »", t))


def construire_fichiers_techniques(articles):
    # Dates du plan du site : changement réel du contenu (registre) pour les pages fixes ; pour les articles, la date
    # « maj » affichée et donnée dans dateModified (audit du 13/10/2026 : une seule date par article, partout).
    fixes = ["/", "/articles/", "/la-formation/", "/guides-gratuits/", "/test-stress-anxiete/", "/respiration-guidee/",
             "/ressources-urgence/", "/exercices-respiration/", "/fiche-respiration/", "/journal-humeur/", "/ressources-libres/", "/videos/", "/glossaire/", "/questions-frequentes/",
             "/accessibilite/", "/a-propos/", "/methode-editoriale/", "/mentions-legales/"]
    fixes += [f"/{th['slug']}/" for th in SITE.get("themes", {}).values()]
    dates = dates_contenu(fixes + [f"/{a['slug']}/" for a in articles])
    pages = [(p, dates[p]) for p in fixes] + [(f"/{a['slug']}/", a["maj"]) for a in articles]
    # Images de chaque article (photo principale et image à épingler), pour Google Images.
    images_page = {f"/{a['slug']}/": [a["images"][1200][0]] + ([a["epingle"]] if a.get("epingle") else [])
                   for a in articles if a.get("images")}
    def entree(p, d):
        imgs = "".join(f"<image:image><image:loc>{URL}{i}</image:loc></image:image>" for i in images_page.get(p, []))
        return f"<url><loc>{URL}{p}</loc><lastmod>{d}</lastmod>{imgs}</url>\n"
    ecrire("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
           + "".join(entree(p, d) for p, d in pages)
           + "</urlset>\n")
    robots_ia = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot",
                 "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot",
                 "Bingbot", "Googlebot"]
    ecrire("robots.txt", "# Le site est ouvert aux moteurs de recherche et aux assistants IA.\n"
           + "".join(f"User-agent: {r}\nAllow: /\n\n" for r in robots_ia)
           + f"User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n")
    # llms.txt (format llmstxt.org) : résumé du site pour les assistants IA.
    lignes = [f"# {SITE['nom']}", "", f"> {SITE['description']}", "",
              f"Site francophone écrit par {SITE['auteur']['nom']} ({SITE['auteur']['role'].lower()}), qui n'est pas "
              "professionnel de santé : chaque article cite ses sources (Inserm, HAS, Assurance maladie, études "
              "publiées) et indique quand consulter. Contenu libre d'accès, sans publicité.", "",
              "## Articles", ""]
    for cle, nom in SITE["categories"].items():
        for a in [a for a in articles if a["categorie"] == cle]:
            lignes.append(f"- [{a['titre']}]({URL}/{a['slug']}/): {a['description']}")
    lignes += ["", "## Thèmes", ""] + [f"- [{th['titre']}]({URL}/{th['slug']}/): {th['description']}"
                                        for th in SITE.get("themes", {}).values()]
    lignes += ["", "## Outils", "",
               f"- [Test de stress et d'anxiété]({URL}/test-stress-anxiete/): questionnaire GAD-7 (7 questions validées, "
               "score de 0 à 21, seuils 5, 10 et 15) suivi de 6 questions d'orientation (nuits, travail, corps) qui "
               "donnent un profil et des priorités. Calcul dans le navigateur, aucune donnée envoyée, pas un diagnostic.",
               f"- [Exercices de respiration]({URL}/exercices-respiration/): minuteur visuel gratuit pour la cohérence cardiaque (5-5), "
               "la respiration carrée (4-4-4-4) et la 4-7-8, avec les études qui les ont testées et leurs limites.",
               f"- [Fiche des 5 exercices de respiration]({URL}/fiche-respiration/): fiche gratuite à imprimer (A4, PDF "
               f"{URL}/fiche-respiration/fiche-respiration.pdf) : respiration lente 4-6, cohérence cardiaque 5-5, soupir "
               "physiologique, respiration carrée et 4-7-8, pas à pas, avec ce qu'en disent les études et quand consulter.",
               f"- [Respiration guidée 4-6]({URL}/respiration-guidee/): trois audios gratuits sans voix (3, 5 et 10 minutes), "
               "sur la musique « Deep Relaxation » de Kevin MacLeod (CC BY 4.0), "
               "pour respirer à 6 respirations par minute (inspirer 4 s, expirer 6 s), avec les études qui fondent ce rythme.",
               f"- [Ressources d'urgence]({URL}/ressources-urgence/): numéros d'urgence (15, 112, 114), prévention du suicide (3114), "
               "lignes d'écoute (SOS Amitié, Suicide Écoute, Fil Santé Jeunes, 3040, Nightline) et Mon soutien psy, vérifiés sur les sites officiels."]
    lignes += [f"- [Glossaire]({URL}/glossaire/): définitions sourcées (cortisol, nerf vague, cohérence cardiaque, charge mentale, burn-out, GAD-7…).",
               f"- [Questions fréquentes]({URL}/questions-frequentes/): qui écrit le site, urgence, test, données personnelles, guide et programme.",
               f"- [Accessibilité]({URL}/accessibilite/): déclaration d'accessibilité et résultats des tests.",
               f"- [Journal d'humeur]({URL}/journal-humeur/): noter humeur, stress et nuit chaque jour ; les notes restent sur l'appareil, rien n'est envoyé."]
    lignes += ["", "## Guide gratuit", ""]
    for g in [SITE["guides"][OFFRE]]:
        lignes.append(f"- [{g['titre']}]({g['url']}): {g['accroche']} " + " ; ".join(g["points"]) + ".")
    if SITE.get("formation"):
        f = SITE["formation"]
        lignes += ["", "## Formation payante", "",
                   f"- [{f['titre']}]({URL}/la-formation/): programme en ligne pour calmer le mental le soir — "
                   + "; ".join(t for t, _ in f["modules"]) + f". {f['prix_detail']}, garantie 7 jours."
                   " Outils de bien-être, pas un traitement médical."]
    lignes += ["", "## Optional", "",
               f"- [Texte intégral de tous les articles]({URL}/llms-full.txt)",
               f"- [À propos de l'auteur]({URL}/a-propos/)", f"- [Méthode éditoriale et choix des sources]({URL}/methode-editoriale/)", f"- [Mentions légales]({URL}/mentions-legales/)", ""]
    ecrire("llms.txt", "\n".join(lignes))
    complet = [f"# {SITE['nom']} — texte intégral des articles", "",
               f"Source : {URL} — chaque article ci-dessous est aussi publié à l'adresse indiquée.", ""]
    for a in articles:
        complet += ["---", "", f"# {a['titre']}", "", f"Adresse : {URL}/{a['slug']}/",
                    f"Mis à jour le {date_fr(a['maj'])} — par {SITE['auteur']['nom']}", "", a["intro"], ""]
        if a["resume"]:
            complet += ["## L'essentiel", ""] + [f"- {p}" for p in a["resume"]] + [""]
        complet += [md_brut(a["corps_md"]), ""]
        if a["faq"]:
            complet += ["## Questions fréquentes", ""] + [f"### {q}\n\n{md_brut(r)}\n" for q, r in a["faq"]]
        if a["sources"]:
            complet += ["## Sources", ""] + [f"{i + 1}. [{t}]({u.replace('(', '%28').replace(')', '%29')})" for i, (t, u) in enumerate(a["sources"])] + [""]
    ecrire("llms-full.txt", "\n".join(complet))
    # Flux RSS.
    items = "".join(
        f"<item><title>{xml_escape(a['titre'])}</title><link>{URL}/{a['slug']}/</link>"
        f"<guid>{URL}/{a['slug']}/</guid><description>{xml_escape(a['description'])}</description>"
        f"<pubDate>{datetime.datetime.fromisoformat(a['date']).strftime('%a, %d %b %Y 08:00:00 +0000')}</pubDate></item>"
        for a in articles)
    ecrire("feed.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>'
           f"<title>{xml_escape(SITE['nom'])}</title><link>{URL}/</link><language>fr</language>"
           f"<description>{xml_escape(SITE['description'])}</description>{items}</channel></rss>\n")
    ecrire("CNAME", SITE["domaine"] + "\n")
    ecrire(".nojekyll", "")
    if SITE.get("indexnow"):
        ecrire(f"{SITE['indexnow']}.txt", SITE["indexnow"])
    ecrire("style.css", CSS_SITE)
    shutil.copytree(os.path.join(RACINE, "contenu", "polices"), os.path.join(SORTIE, "polices"))
    shutil.copytree(os.path.join(RACINE, "contenu", "audio"), os.path.join(SORTIE, "audio"))
    shutil.copytree(os.path.join(RACINE, "contenu", "videos"), os.path.join(SORTIE, "videos"), dirs_exist_ok=True)
    copier_illustrations()
    ecrire("favicon.svg", LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    # Logo PNG (données structurées) et image de partage par défaut.
    logo = Image.new("RGB", (512, 512), "#0F1724")
    from PIL import ImageDraw
    d = ImageDraw.Draw(logo)
    d.ellipse((56, 56, 456, 456), fill="#DFD5C6")
    d.ellipse((150, 96, 470, 416), fill="#0F1724")
    d.ellipse((40, 40, 472, 472), outline="#8FBF9A", width=10)
    logo.save(os.path.join(SORTIE, "logo.png"), optimize=True)
    defaut = Image.new("RGB", (1200, 630), "#0F1724")
    d = ImageDraw.Draw(defaut)
    d.ellipse((80, 165, 380, 465), fill="#DFD5C6")
    d.ellipse((150, 140, 420, 410), fill="#0F1724")
    d.ellipse((68, 153, 392, 477), outline="#3A5F43", width=8)
    try:
        from PIL import ImageFont
        police = ImageFont.truetype(os.path.join(DEPOT, "Poppins-Bold.ttf"), 72)
        police2 = ImageFont.truetype(os.path.join(DEPOT, "Poppins-Regular.ttf"), 34)
        d.text((470, 200), SITE["nom"], font=police, fill="#DFD5C6")
        d.text((472, 310), "Ton système nerveux mérite une trêve.", font=police2, fill="#8FBF9A")
    except OSError:
        pass
    os.makedirs(os.path.join(SORTIE, "img"), exist_ok=True)
    for nom in os.listdir(os.path.join(RACINE, "contenu", "img")):
        if os.path.isdir(os.path.join(RACINE, "contenu", "img", nom)):
            continue  # img/exercices/ : copié par copier_illustrations()
        shutil.copy(os.path.join(RACINE, "contenu", "img", nom), os.path.join(SORTIE, "img", nom))
    defaut.save(os.path.join(SORTIE, "img", "og-defaut.jpg"), quality=85)


def main():
    if os.path.isdir(SORTIE):
        shutil.rmtree(SORTIE)
    os.makedirs(SORTIE)
    shutil.copyfile(os.path.join(RACINE, "contenu", "mesure-ga4.js"), os.path.join(SORTIE, "mesure-ga4.js"))
    dossier = os.path.join(RACINE, "contenu", "articles")
    articles = [lire_article(os.path.join(dossier, f)) for f in sorted(os.listdir(dossier)) if f.endswith(".md")]
    ordre = list(SITE["articles"])
    articles.sort(key=lambda a: ordre.index(a["slug"]) if a["slug"] in ordre else len(ordre))
    for a in articles:
        a["images"] = preparer_image(a["image"], a["slug"])
        a["epingle"] = image_epingle(a) if a["images"] else None
    for a in articles:
        construire_article(a, articles)
    construire_accueil(articles)
    construire_liste(articles)
    for cle in SITE.get("themes", {}):
        construire_theme(cle, articles)
    construire_guides()
    construire_test(articles)
    construire_respiration()
    construire_urgences()
    construire_exercices()
    construire_fiche()
    construire_glossaire()
    construire_faq()
    construire_journal()
    construire_recherche()
    if SITE.get("formation"):
        construire_formation()
    construire_page_fixe("a-propos.md", "/a-propos/", nav="/a-propos/")
    construire_page_fixe("methode-editoriale.md", "/methode-editoriale/")
    construire_page_fixe("ressources-libres.md", "/ressources-libres/")
    construire_videos()
    mentions = open(os.path.join(RACINE, "contenu", "pages", "mentions-legales.md"), encoding="utf-8").read()
    if balise_mesure() and "n'utilise aucun outil de mesure d'audience" in mentions:
        sys.exit("Mesure d'audience activée : mettre d'abord à jour les mentions légales (elles disent « aucun outil de mesure d'audience »).")
    construire_page_fixe("mentions-legales.md", "/mentions-legales/")
    construire_page_fixe("accessibilite.md", "/accessibilite/")
    construire_404()
    construire_index_recherche(articles)
    construire_fichiers_techniques(articles)
    maj_pdf_fiche()
    print(f"{len(articles)} articles construits dans site/_build/ :",
          ", ".join(f"{a['slug']} ({a['mots']} mots, {len(a['sources'])} sources)" for a in articles))


if __name__ == "__main__":
    main()
