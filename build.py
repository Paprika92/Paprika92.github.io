#!/usr/bin/env python3
"""Génère les pages HTML du portfolio à partir du tableau APPS.

Usage : python3 build.py
Produit : index.html, sur-moi.html, contact.html, apps/*.html
"""

import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# Incrémenter à chaque modification de css/style.css pour invalider le cache
# (GitHub Pages sert le CSS avec max-age=600).
CSS_VERSION = "5"

# ---------------------------------------------------------------------------
# Données centrales — une entrée par app, dans l'ordre du carrousel.
# Les chemins d'images sont relatifs à la racine du site (img/...).
# ---------------------------------------------------------------------------

APPS = [
    {
        "slug": "vivement",
        "name": "Vivement",
        "tagline": "Les dates qui comptent, en widgets",
        "accent": "#7A2FB5",
        "category": "Utilitaires · Widgets · 2026",
        "year": "2026",
        "platform": "iPhone · iPad · Mac · Apple Watch",
        "ecran": "img/vivement_ecran.png",
        "desc": "Vivement répond à une question simple : « c'est quand, déjà ? ». L'app rassemble 20 modules de dates du quotidien français — jours fériés et ponts, vacances scolaires, poubelles, paie, congés, lune, soldes… — et propose un Atelier pour composer son widget : choix des modules, taille, 3 styles et 8 couleurs d'accent. On le pose ensuite sur iPhone, iPad, Mac et Apple Watch. Aucune donnée collectée : pas de compte, pas de pub, synchronisation par iCloud privé. Gratuit, avec un achat unique Vivement Premium à 2,99 €.",
        "features": [
            "20 modules de dates du quotidien français",
            "Jours fériés et ponts, vacances scolaires, poubelles, paie, congés, lune, soldes…",
            "Atelier : composez votre widget (modules, taille, 3 styles, 8 couleurs d'accent)",
            "Widgets sur iPhone, iPad, Mac et Apple Watch",
            "Aucune donnée collectée : pas de compte, pas de pub, iCloud privé",
            "Gratuit, achat unique Premium à 2,99 €",
        ],
        "stack": ["SwiftUI natif", "WidgetKit", "CloudKit"],
        "gallery": [
            "img/vivement-iphone-01.png",
            "img/vivement-iphone-02.png",
            "img/vivement-iphone-03.png",
            "img/vivement-iphone-04.png",
        ],
        "store_id": "id6818991123",
        "website": "https://vivement.studiopaprika.fr",
    },
    {
        "slug": "hypetogo",
        "name": "HypeToGo",
        "tagline": "Tous les événements de Paris",
        "accent": "#6C4CF0",
        "category": "Sorties · Événements · 2026",
        "year": "2026",
        "ecran": "img/hypetogo_ecran.png",
        "desc": "HypeToGo regroupe les événements de Paris intra-muros : concerts, expos, soirées, spectacles… Explorez par liste ou par carte autour de vous, gardez vos favoris et organisez vos sorties dans un planning présenté en timeline, avec notifications pour ne rien rater.",
        "features": [
            "Événements Paris intra-muros",
            "Exploration liste & carte autour de soi",
            "Favoris et planning en timeline",
            "Badges Ce soir / Demain",
            "Notifications",
            "Sources officielles agrégées",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "Supabase", "Cartographie"],
        "gallery": [
            "img/Hypetogo_Acceuil.jpg",
            "img/Hypetogo1.jpg",
            "img/Hypetogo3.jpg",
            "img/Hypetogo5.jpg",
            "img/Hypetogo4.jpg",
        ],
        "store_id": "id6772987346",
        "website": "https://hypetogo.studiopaprika.fr/",
    },
    {
        "slug": "grimoa",
        "name": "Grimoa",
        "tagline": "Le patrimoine français autour de vous",
        "accent": "#5B3A6E",
        "category": "Voyage · Culture · 2026",
        "year": "2026",
        "ecran": "img/grimoa_ecran.png",
        "desc": "Grimoa révèle le patrimoine français qui vous entoure : 208 380 lieux (monuments historiques mais aussi lavoirs, croix, menhirs et curiosités locales) affichés sur une carte. Validez vos visites sur place par géolocalisation, collectionnez des badges et remplissez la carte de France département par département.",
        "features": [
            "208 380 lieux référencés",
            "Validation des visites par géolocalisation (< 100 m)",
            "Collection de badges",
            "Carte de France à compléter",
            "Monuments historiques & curiosités locales",
            "100% gratuit, local, sans compte",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "Cartographie", "Géolocalisation"],
        "gallery": [
            "img/grimoa_Accueil.jpg",
            "img/grimoa-02-fiche.jpg",
            "img/grimoa-03-collection.png",
            "img/grimoa-04-badges.png",
            "img/grimoa-05-journal.jpg",
        ],
        "store_id": "id6793055341",
        "website": "https://grimoa.studiopaprika.fr/",
    },
    {
        "slug": "geodex",
        "name": "Geodex",
        "tagline": "La géographie du monde, hors-ligne",
        "accent": "#1F5FA8",
        "category": "Éducation · Quiz · 2025",
        "year": "2025",
        "ecran": "img/geodex_ecran.png",
        "desc": "Geodex est une app de géographie entièrement hors-ligne, pensée comme un atlas de luxe : explorez le monde sur un globe 3D interactif, testez vos connaissances avec des quiz de placement à plusieurs niveaux de difficulté, et parcourez des fiches pays riches. Tout est embarqué, aucune connexion nécessaire.",
        "features": [
            "Globe 3D interactif",
            "Quiz : pays, capitales, drapeaux, mers",
            "4 niveaux de difficulté",
            "Fiches pays riches (195 pays)",
            "100% hors-ligne, sans compte",
            "Progression et badges",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "Rendu de globe (d3-geo, TopoJSON)", "RevenueCat"],
        "gallery": [
            "img/Geodex_Accueil.jpg",
            "img/Geodex_modes.jpg",
            "img/Geodex_quiz.jpg",
            "img/geodex_collection.jpg",
            "img/Geodex_profil.jpg",
        ],
        "store_id": "id6779577722",
        "website": "https://geodex.studiopaprika.fr/",
    },
    {
        "slug": "retour",
        "name": "Retour",
        "tagline": "Le rituel du retour de voyage",
        "accent": "#2B2B2B",
        "category": "Voyage · Lifestyle · 2026",
        "year": "2026",
        "ecran": "img/retour_ecran.png",
        "desc": "Retour est une app 100 % locale, sans backend ni compte. Elle dort, et se réveille d'elle-même au retour de voyage (géofencing : absence de plus de 48 h à plus de 50 km de la maison). Elle reconstruit alors le voyage depuis la photothèque (dates + GPS EXIF, rien ne quitte le téléphone) et le présente comme un chapitre de livre à annoter : une question littéraire par étape, des planches photo à retenir ou écarter. On donne un titre au voyage, puis le chapitre est gravé, immuable, tampon rouge type passeport. Les chapitres s'accumulent dans une bibliothèque : table des matières et planisphère. Gratuit, premier chapitre offert. Achat unique 4,99 € : Le livre complet.",
        "features": [
            "Détection automatique du retour de voyage (géofencing)",
            "Reconstruction du voyage depuis la photothèque (100 % local)",
            "Chapitre de livre à annoter, une question par étape",
            "Gravure immuable, tampon type passeport",
            "Bibliothèque : table des matières + carte des voyages",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Géolocalisation (géofencing)", "expo-media-library (EXIF)", "d3-geo", "StoreKit"],
        "gallery": [
            "img/retour-01.png",
            "img/retour-02.png",
            "img/retour-03.png",
            "img/retour-04.png",
        ],
        "store_id": "id6776993896",
        "website": "https://retour.studiopaprika.fr",
    },
    {
        "slug": "monkawa",
        "name": "Mon Kawa",
        "tagline": "Votre compagnon café du quotidien",
        "accent": "#B4633A",
        "category": "Lifestyle · Food · 2026",
        "year": "2026",
        "ecran": "img/monkawa_ecran.png",
        "desc": "Mon Kawa aide les amateurs de café à mieux préparer, suivre et déguster : un coach de préparation étape par étape avec timer, un carnet de cafés avec photos et notes, un suivi de fraîcheur des paquets et des statistiques de palais. 100% local : zéro compte, zéro pub, zéro backend.",
        "features": [
            "Coach de préparation avec timer étape par étape",
            "Ajustements itératifs des recettes",
            "Carnet de cafés avec photos & notes",
            "Suivi de fraîcheur (Frais / À finir / Fatigué)",
            "Statistiques de palais",
            "Aucun compte, aucune pub",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "AsyncStorage"],
        "gallery": [
            "img/kawa_Accueil.png",
            "img/kawa-2.png",
            "img/kawa-3.png",
            "img/kawa-4.png",
            "img/kawa-5.png",
        ],
        "store_id": "id6789859509",
        "website": "https://monkawa.studiopaprika.fr/",
    },
    {
        "slug": "microcotiz",
        "name": "MicroCotiz",
        "tagline": "Le compagnon des auto-entrepreneurs",
        "accent": "#3A665B",
        "category": "Finance · Productivité · 2026",
        "year": "2026",
        "ecran": "img/microcotiz_ecran.png",
        "desc": "MicroCotiz accompagne les auto-entrepreneurs au quotidien : saisie du chiffre d'affaires, livre des recettes, jauges des seuils micro et TVA en temps réel, simulation des cotisations URSSAF et rappels des échéances de déclaration. L'app fonctionne entièrement hors-ligne, sans compte, et embarque les barèmes officiels à jour.",
        "features": [
            "Suivi du CA et livre des recettes",
            "Jauges seuils micro & TVA en temps réel",
            "Simulateur de cotisations URSSAF",
            "Rappels des échéances de déclaration",
            "Export PDF du livre des recettes (Pro)",
            "Astuces & économies méconnues (ACRE…)",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "RevenueCat", "Notifications locales"],
        "gallery": [
            "img/Microcotiz_Accueil.jpg",
            "img/Microcotizsaisie-appstore.jpg",
            "img/Microcotizdeclaration-guidee-appstore.jpg",
            "img/Microcotizdeclarations-appstore.jpg",
            "img/Microcotizfiche-conseil-appstore.jpg",
        ],
        "store_id": "id6793455032",
        "website": "https://microcotiz.fr/",
    },
    {
        "slug": "dimanche",
        "name": "Dimanche",
        "tagline": "L'app qui n'ouvre que le dimanche soir",
        "accent": "#17151C",
        "category": "Lifestyle · Réflexion · 2026",
        "year": "2026",
        "ecran": "img/dimanche_ecran.png",
        "desc": "Dimanche est une app mono-usage au concept radical : elle ne s'ouvre que le dimanche, de 18h à 22h. Trois questions par semaine (ce que vous voulez retenir, ce que vous avez laissé filer, ce que vous voulez planter), et vos réponses s'accumulent sur 52 semaines pour former le livre de votre année.",
        "features": [
            "Ouverte uniquement le dimanche 18h–22h",
            "3 questions de réflexion par semaine",
            "52 semaines de réponses accumulées",
            "Votre année transformée en livre",
            "Design sombre, silencieux, sans distraction",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "Notifications"],
        "gallery": [
            "img/dimanche_Accueil.png",
            "img/dimanche-cap-2.png",
            "img/dimanche-cap-3.png",
            "img/dimanche-cap-4.png",
            "img/dimanche-cap-5.png",
        ],
        "store_id": "id6775904530",
        "website": "https://dimanche.studiopaprika.fr/",
    },
    {
        "slug": "risqcheck",
        "name": "RisqCheck",
        "tagline": "Les risques naturels de votre adresse",
        "accent": "#2D5A3D",
        "category": "Utilitaire · Immobilier · 2026",
        "year": "2026",
        "ecran": "img/risqcheck_ecran.png",
        "desc": "RisqCheck établit un diagnostic complet des risques naturels et technologiques pour n'importe quelle adresse en France : inondation, retrait-gonflement des argiles, séismes, radon, sites industriels… Le tout à partir des données publiques officielles Géorisques, présenté simplement et lisiblement.",
        "features": [
            "18 risques analysés par adresse",
            "Données officielles Géorisques",
            "Historique des catastrophes naturelles (CatNat)",
            "Analyse argile au niveau de la parcelle",
            "Comparateur d'adresses",
            "Fonctionne sans compte",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "API Géorisques", "RevenueCat"],
        "gallery": [
            "img/Risqcheck_Accueil.png",
            "img/Risqcheckdiagnostic.jpg",
            "img/Risqcheckcomparateur.jpg",
            "img/Risqcheckdroits-catnat.jpg",
        ],
        "store_id": "id6790358442",
        "website": "https://risqcheck.studiopaprika.fr/",
    },
    {
        "slug": "grattis",
        "name": "Grattis",
        "tagline": "Offrez un ticket à gratter personnalisé",
        "accent": "#7B4FC9",
        "category": "Lifestyle · Cadeau · 2026",
        "year": "2026",
        "ecran": "img/grattis_ecran.png",
        "desc": "Grattis transforme une photo, un message ou un bon pour en ticket à gratter, caché sous une feuille métallisée. On choisit son foil, on programme la révélation, puis on envoie un lien à chaque destinataire. Il gratte du bout du doigt, et vous recevez en retour le replay de son grattage avec sa réaction.",
        "features": [
            "Trois contenus à cacher : une photo avec légende, un message ou un bon pour",
            "Des masques métallisés au choix (or, argent, holo, rose…), avec texte et picto personnalisables",
            "Révélation programmée : le destinataire voit un compte à rebours jusqu'au jour J",
            "Plusieurs destinataires, chacun avec son propre lien et une expiration réglable (7 jours, 30 jours, jamais)",
            "Replay du grattage et réaction du destinataire, à revoir et à partager",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "Skia (rendu du grattage)", "RevenueCat", "Cloudflare Workers (KV + R2)", "i18next (multilingue)", "Notifications push"],
        "gallery": [
            "img/01-home-fr.png",
            "img/02-editor-fr.png",
            "img/03-mask-fr.png",
            "img/04-sending-fr.png",
            "img/05-replay-fr.png",
        ],
        "store_id": "id6810299190",
        "website": "https://grattis.studiopaprika.fr/",
    },
    {
        "slug": "reliq",
        "name": "Reliq",
        "tagline": "La galerie de tes goûts culturels",
        "accent": "#C9B37E",
        "category": "Culture · Galerie · 2026",
        "year": "2026",
        "ecran": "img/reliq_ecran.png",
        "desc": "Reliq expose les livres, albums, jeux vidéo et films préférés comme des reliques dans une galerie éditoriale privée. Quatre salles — Bibliothèque, Discothèque, Ludothèque, Cinémathèque — de dix pièces maximum : l'ordre est le classement, et le N°1 fait la couverture. Chaque œuvre a son cartel de musée, les vraies covers sont récupérées automatiquement, et tout reste sur l'iPhone : pas de compte, pas de pub, aucune donnée collectée.",
        "features": [
            "Quatre salles classées du N°1 au N°10, le N°1 en couverture",
            "Deux accueils : le Salon (mur d'accrochage) ou le Cabinet (vue par salle)",
            "Recherche pré-remplie via TMDB, RAWG, Open Library et iTunes, ou cover générative hors-ligne",
            "Cartel de musée par œuvre : note, histoire, fiche technique, presse, tags",
            "Partage en carte 9:16 pour les stories",
            "Widget écran d'accueil, thèmes Nuit et Jour, sauvegarde locale",
        ],
        "stack": ["React Native", "Expo", "TypeScript", "Expo Router", "Zustand", "Reanimated", "TMDB", "RAWG", "Open Library", "API iTunes"],
        "gallery": [
            "img/reliq-01-salon.png",
            "img/reliq-02-fiche.png",
            "img/reliq-03-detail.png",
            "img/reliq-04-liste.png",
            "img/reliq-05-partage.png",
            "img/reliq-06-widget.png",
        ],
        "store_id": "id6789882523",
        "website": "https://reliq.studiopaprika.fr/",
    },
]


# ---------------------------------------------------------------------------
# Blocs communs
# ---------------------------------------------------------------------------

def head(title, description, root="", noindex=False):
    robots = '\n<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">{robots}
<link rel="icon" type="image/png" sizes="32x32" href="{root}favicon.png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..800&family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}css/style.css?v={CSS_VERSION}">
</head>
<body>"""


def header(active, root="", onepage=False):
    if onepage:
        links = [
            ("Projets", "#projets"),
            ("Sur moi", "#sur-moi"),
            ("Contact", "#contact"),
        ]
    else:
        links = [
            ("Projets", f"{root}index.html"),
            ("Sur moi", f"{root}index.html#sur-moi"),
            ("Contact", f"{root}index.html#contact"),
        ]
    active_attr = ' class="active"'
    nav = "\n".join(
        f'    <a href="{href}"{active_attr if label == active else ""}>{label}</a>'
        for label, href in links
    )
    return f"""<header>
  <a class="logo" href="{root}index.html">Portfolio</a>
  <div class="status mono"><span class="dot"></span>Disponible · 2026</div>
  <nav>
{nav}
  </nav>
</header>"""


def footer(root=""):
    return f"""<footer class="sitefooter">
  <span>© 2026 Tom Soghomonian · Studio Paprika</span>
  <nav>
    <a href="{root}mentions-legales.html">Mentions légales</a>
    <a href="{root}confidentialite.html">Confidentialité</a>
  </nav>
</footer>"""


def phone(app, indent, root=""):
    return (
        f'{indent}<div class="phone">\n'
        f'  <div class="screen"><img class="shot" src="{root}{app["ecran"]}" alt="Écran d\'accueil de {app["name"]}"></div>\n'
        f'</div>'
    )


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------

def section_projets():
    cards = []
    for app in APPS:
        cards.append(
            f'<a class="card" href="apps/{app["slug"]}.html" aria-label="{app["name"]}">\n'
            f'  <span class="apptitle">{app["name"]}</span>\n'
            f'{phone(app, "  ")}\n'
            f'  <span class="tag">{app["tagline"]}</span>\n'
            f'</a>'
        )
    dashes = "".join(f'<button aria-label="Aller à {app["name"]}"></button>' for app in APPS)
    return f"""<section id="projets">
<div id="stage">
  <div class="rail" id="rail" aria-label="Mes applications">
{chr(10).join(cards)}
  </div>
</div>
<div class="bottombar">
  <div class="who">Tom Soghomonian<br><em>Développeur d'apps</em></div>
  <div class="dashes" id="dashes">{dashes}</div>
  <div id="currentName">{APPS[0]["name"]}</div>
</div>
</section>"""


def section_surmoi():
    applist = "".join(
        f'<a href="apps/{app["slug"]}.html" style="--c:{app["accent"]}">{app["name"]}<i></i></a>'
        for app in APPS
    )
    return f"""<section class="page" id="sur-moi">
  <span class="mono" style="color:var(--muted)">Sur moi</span>
  <h1 class="giant">Tom<br>Soghomonian</h1>
  <p class="big" style="margin-top:30px">Développeur iOS indépendant de <span id="age">32</span> ans, basé à Paris. Je conçois, développe et publie mes propres applications de A à Z : de l'idée au design, du code jusqu'à l'App Store.</p>
  <div class="facts">
    <div><strong>{len(APPS)}</strong><span>apps développées</span></div>
    <div><strong>iOS</strong><span>React Native · Expo · TypeScript</span></div>
    <div><strong>Solo</strong><span>design, dev, publication</span></div>
  </div>
  <span class="mono sec-title">Mon parcours</span>
  <p class="desc">Formé au web design (BTS), je me suis ensuite spécialisé en développement mobile en autodidacte. Aujourd'hui je construis des apps iOS complètes en solo : chaque projet part d'une idée simple, passe par le design, le développement, les tests, puis la publication et le suivi sur l'App Store. Micro-entrepreneur, je gère aussi tout le reste : fiches store, sites vitrines, marketing, support.</p>
  <span class="mono sec-title">Ma façon de travailler</span>
  <p class="desc">Je crois aux apps qui font une chose, et qui la font bien : des interfaces épurées, sans compte quand c'est possible, sans pub, respectueuses des données. Ma stack est la même sur tous mes projets (React Native, Expo, TypeScript), ce qui me permet d'aller vite de l'idée au store. Certaines de mes apps tournent sur mon propre backend auto-hébergé.</p>
  <span class="mono sec-title">Et aussi</span>
  <p class="desc">Je suis disponible pour développer votre application : particulier, indépendant ou petite entreprise, je prends en charge le projet de A à Z, du cahier des charges à la mise en ligne. <a href="#contact" style="border-bottom:2px solid var(--line)">Contactez-moi</a>.</p>
  <span class="mono sec-title">Mes apps</span>
  <div class="applist">{applist}</div>
</section>"""


def section_contact():
    return """<section class="page" id="contact">
  <span class="mono" style="color:var(--muted)">Contact</span>
  <h1 class="giant">Parlons-en</h1>
  <p class="big" style="margin-top:30px">Un projet d'app, une question, une collaboration ? Écrivez-moi.</p>
  <div class="contactlinks">
    <a href="mailto:soghomoniantom@gmail.com">soghomoniantom@gmail.com</a>
    <a href="https://github.com/Paprika92" target="_blank" rel="noopener">github.com/Paprika92</a>
    <a href="https://www.malt.fr/profile/tomsoghomoniantom" target="_blank" rel="noopener">malt.fr · freelance</a>
    <a href="https://www.codeur.com/-tomsogho" target="_blank" rel="noopener">codeur.com · freelance</a>
  </div>
  <p class="mono" style="color:var(--muted);margin-top:40px">Basé à Paris · Réponse sous 24h</p>
</section>"""


def build_index():
    names = ", ".join(f"'{app['name']}'" for app in APPS)
    return head(
        "Portfolio · Tom Soghomonian, développeur d'apps",
        f"Portfolio de Tom Soghomonian, développeur d'apps iOS indépendant. {len(APPS)} applications publiées.",
    ) + "\n" + header("Projets", onepage=True) + f"""
<main>
{section_projets()}
{section_surmoi()}
{section_contact()}
</main>
{footer()}
<script>
const NAMES = [{names}];
""" + """const rail = document.getElementById('rail');
const dashes = document.getElementById('dashes');
const currentName = document.getElementById('currentName');
[...dashes.children].forEach((b,i)=>b.addEventListener('click',()=>{
  rail.children[i].scrollIntoView({behavior:'smooth', inline:'center', block:'nearest'});
}));
function syncActive(){
  const mid = rail.scrollLeft + rail.clientWidth/2;
  let best=0, bd=Infinity;
  [...rail.children].forEach((el,i)=>{
    const c = el.offsetLeft + el.offsetWidth/2;
    const d = Math.abs(c-mid);
    if(d<bd){bd=d;best=i;}
  });
  currentName.textContent = NAMES[best];
  [...dashes.children].forEach((el,i)=>el.classList.toggle('on', i===best));
}
rail.addEventListener('scroll', ()=>requestAnimationFrame(syncActive), {passive:true});
window.addEventListener('resize', syncActive);
syncActive();
document.getElementById('age').textContent = (function(){
  const b = new Date(1994, 1, 16); // 16 février 1994
  const n = new Date();
  let a = n.getFullYear() - b.getFullYear();
  if (n.getMonth() < 1 || (n.getMonth() === 1 && n.getDate() < 16)) a--;
  return a;
})();
</script>
</body>
</html>"""


def build_redirect(anchor, title):
    url = f"index.html#{anchor}"
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta http-equiv="refresh" content="0; url={url}">
<title>{title}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://paprika92.github.io/{url}">
<script>location.replace('{url}');</script>
</head>
<body>
<p><a href="{url}">Cette page a déménagé : cliquez ici si la redirection ne se fait pas.</a></p>
</body>
</html>"""


def build_mentions():
    app_names = ", ".join(app["name"] for app in APPS)
    return head(
        "Mentions légales · Tom Soghomonian",
        "Mentions légales du site portfolio de Tom Soghomonian (Studio Paprika).",
        noindex=True,
    ) + "\n" + header("") + f"""
<main class="page">
  <a class="crumb mono" href="index.html">← Retour</a>
  <span class="mono" style="color:var(--muted)">Légal</span>
  <h1 class="giant">Mentions légales</h1>
  <span class="mono sec-title">Éditeur du site</span>
  <p class="desc">Le site studiopaprika.fr est édité par Tom Soghomonian, entrepreneur individuel (micro-entrepreneur).<br>
  SIRET : 838 706 026 00013<br>
  Adresse : 4 rue René Cassin, 92500 Rueil-Malmaison, France<br>
  Contact : <a href="mailto:soghomoniantom@gmail.com" style="border-bottom:2px solid var(--line)">soghomoniantom@gmail.com</a></p>
  <span class="mono sec-title">Directeur de la publication</span>
  <p class="desc">Tom Soghomonian.</p>
  <span class="mono sec-title">Hébergement</span>
  <p class="desc">Le site est hébergé par GitHub, Inc. (service GitHub Pages)<br>
  88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis<br>
  <a href="https://pages.github.com" target="_blank" rel="noopener" style="border-bottom:2px solid var(--line)">pages.github.com</a></p>
  <span class="mono sec-title">Propriété intellectuelle</span>
  <p class="desc">L'ensemble du contenu de ce site (textes, visuels, captures d'écran, code) est la propriété de Tom Soghomonian, sauf mention contraire. Les applications présentées ({app_names}), leurs noms et leurs visuels sont également sa propriété. Toute reproduction, représentation ou exploitation, totale ou partielle, sans autorisation écrite préalable, est interdite.</p>
  <span class="mono sec-title">Données personnelles</span>
  <p class="desc">Ce site est un site vitrine statique : il ne collecte aucune donnée personnelle et n'utilise ni cookies ni traceurs. Pour en savoir plus, consultez la <a href="confidentialite.html" style="border-bottom:2px solid var(--line)">politique de confidentialité</a>.</p>
</main>
{footer()}
</body>
</html>"""


def build_confidentialite():
    return head(
        "Politique de confidentialité · Tom Soghomonian",
        "Politique de confidentialité du site portfolio de Tom Soghomonian (Studio Paprika).",
        noindex=True,
    ) + "\n" + header("") + f"""
<main class="page">
  <a class="crumb mono" href="index.html">← Retour</a>
  <span class="mono" style="color:var(--muted)">Légal</span>
  <h1 class="giant">Confidentialité</h1>
  <p class="desc" style="margin-top:20px;color:var(--muted)">Dernière mise à jour : septembre 2026.</p>
  <span class="mono sec-title">En bref</span>
  <p class="desc">Ce site est un site vitrine statique. Il ne collecte aucune donnée personnelle : pas de compte, pas de formulaire, pas de cookie, pas de traceur, pas d'outil de mesure d'audience ni de publicité.</p>
  <span class="mono sec-title">Hébergement et logs serveur</span>
  <p class="desc">Le site est hébergé par GitHub, Inc. via le service GitHub Pages. Comme tout hébergeur, GitHub peut enregistrer des logs techniques (dont l'adresse IP des visiteurs) pour la sécurité et le bon fonctionnement de son service. Ces données sont traitées par GitHub conformément à sa <a href="https://docs.github.com/site-policy/privacy-policies/github-privacy-statement" target="_blank" rel="noopener" style="border-bottom:2px solid var(--line)">politique de confidentialité</a> ; l'éditeur du site n'y a pas accès et n'en fait aucun usage.</p>
  <span class="mono sec-title">Polices de caractères</span>
  <p class="desc">Les polices du site sont chargées depuis Google Fonts. Lors du chargement d'une page, votre navigateur transmet votre adresse IP aux serveurs de Google. Ce traitement est couvert par la <a href="https://policies.google.com/privacy" target="_blank" rel="noopener" style="border-bottom:2px solid var(--line)">politique de confidentialité de Google</a>.</p>
  <span class="mono sec-title">Contact par e-mail</span>
  <p class="desc">Si vous m'écrivez à <a href="mailto:soghomoniantom@gmail.com" style="border-bottom:2px solid var(--line)">soghomoniantom@gmail.com</a>, votre adresse et le contenu de votre message sont utilisés uniquement pour vous répondre. Ils ne sont ni transmis à des tiers, ni utilisés à des fins commerciales.</p>
  <span class="mono sec-title">Vos droits</span>
  <p class="desc">Conformément au RGPD, vous disposez de droits d'accès, de rectification, d'effacement et d'opposition sur vos données personnelles. Pour toute demande, écrivez à <a href="mailto:soghomoniantom@gmail.com" style="border-bottom:2px solid var(--line)">soghomoniantom@gmail.com</a>. Vous pouvez également adresser une réclamation à la CNIL (<a href="https://www.cnil.fr" target="_blank" rel="noopener" style="border-bottom:2px solid var(--line)">cnil.fr</a>).</p>
</main>
{footer()}
</body>
</html>"""


def build_app(i):
    app = APPS[i]
    platform_label = app.get("platform", "iOS")
    prev_app = APPS[(i - 1) % len(APPS)]
    next_app = APPS[(i + 1) % len(APPS)]
    feat = "".join(f"<li>{f}</li>" for f in app["features"])
    stack = "".join(f"<span>{s}</span>" for s in app["stack"])
    gallery = "".join(
        f'<div class="shot"><img src="../{src}" alt="Capture {app["name"]}" loading="lazy"></div>'
        for src in app["gallery"]
    )
    in_review = app.get("status") == "review"
    if in_review:
        store_cta = '<span class="store soon">En review</span>'
        statut = "En review"
    else:
        store_cta = f'<a class="store" href="https://apps.apple.com/fr/app/{app["store_id"]}" target="_blank" rel="noopener">Voir sur l\'App Store</a>'
        statut = "Sur l'App Store"
    site_cta = (
        f'\n        <a class="store" href="{app["website"]}" target="_blank" rel="noopener">Voir le site</a>'
        if app.get("website")
        else ""
    )
    return head(
        f'{app["name"]} · Portfolio',
        app["tagline"],
        root="../",
    ) + "\n" + header("Projets", root="../") + f"""
<main class="page" style="--accent:{app["accent"]}">
  <a class="crumb mono" href="../index.html">← Projets</a>
  <div class="hero-app">
    <div>
      <span class="mono" style="color:{app["accent"]}">{app["category"]}</span>
      <h1 class="giant">{app["name"]}</h1>
      <p class="tagline">{app["tagline"]}</p>
      <div class="hero-cta">
        {store_cta}{site_cta}
      </div>
    </div>
{phone(app, "    ", root="../")}
  </div>
  <div class="meta">
    <div><span>Plateforme</span><b>{platform_label}</b></div>
    <div><span>Rôle</span><b>Design & développement</b></div>
    <div><span>Année</span><b>{app["year"]}</b></div>
    <div><span>Statut</span><b>{statut}</b></div>
  </div>
  <span class="mono sec-title">L'app</span>
  <p class="desc">{app["desc"]}</p>
  <span class="mono sec-title">Ce qu'elle fait</span>
  <ul class="feat">{feat}</ul>
  <span class="mono sec-title">Outils utilisés</span>
  <div class="stack">{stack}</div>
  <span class="mono sec-title">Captures</span>
  <div class="gallery">{gallery}</div>
  <div class="pagenav">
    <a href="{prev_app["slug"]}.html">← {prev_app["name"]}</a>
    <a href="{next_app["slug"]}.html">{next_app["name"]} →</a>
  </div>
</main>
{footer(root="../")}

<style>
  .gallery .shot img {{ cursor: pointer; }}
  .lb {{
    position: fixed; inset: 0; z-index: 1000;
    background: rgba(0, 0, 0, .85);
    display: flex; align-items: center; justify-content: center;
  }}
  .lb[hidden] {{ display: none; }}
  .lb img {{ max-width: 90vw; max-height: 90vh; object-fit: contain; }}
  .lb button {{
    position: absolute; border: 0; background: none; color: #fff;
    font-size: 2rem; line-height: 1; cursor: pointer; padding: .5rem .9rem;
    opacity: .7; transition: opacity .15s;
  }}
  .lb button:hover {{ opacity: 1; }}
  .lb .lb-close {{ top: .5rem; right: .5rem; }}
  .lb .lb-prev {{ left: .5rem; top: 50%; transform: translateY(-50%); }}
  .lb .lb-next {{ right: .5rem; top: 50%; transform: translateY(-50%); }}
</style>
<div class="lb" id="lb" hidden>
  <img alt="">
  <button class="lb-close" aria-label="Fermer">✕</button>
  <button class="lb-prev" aria-label="Capture précédente">‹</button>
  <button class="lb-next" aria-label="Capture suivante">›</button>
</div>
<script>
(function () {{
  var shots = Array.prototype.slice.call(document.querySelectorAll('.gallery .shot img'));
  if (!shots.length) return;
  var lb = document.getElementById('lb');
  var lbImg = lb.querySelector('img');
  var idx = 0;

  function show(i) {{
    idx = (i + shots.length) % shots.length;
    lbImg.src = shots[idx].src;
    lbImg.alt = shots[idx].alt;
    lb.hidden = false;
  }}
  function close() {{ lb.hidden = true; }}

  shots.forEach(function (img, i) {{
    img.addEventListener('click', function () {{ show(i); }});
  }});
  lb.addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', function (e) {{
    e.stopPropagation(); show(idx - 1);
  }});
  lb.querySelector('.lb-next').addEventListener('click', function (e) {{
    e.stopPropagation(); show(idx + 1);
  }});
  document.addEventListener('keydown', function (e) {{
    if (lb.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(idx - 1);
    else if (e.key === 'ArrowRight') show(idx + 1);
  }});
}})();
</script>
</body>
</html>"""


# ---------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="") as f:
        f.write(content)
    print(f"  {path}")


def main():
    print("Build :")
    write("index.html", build_index())
    write("sur-moi.html", build_redirect("sur-moi", "Sur moi · Tom Soghomonian"))
    write("contact.html", build_redirect("contact", "Contact · Tom Soghomonian"))
    write("mentions-legales.html", build_mentions())
    write("confidentialite.html", build_confidentialite())
    for i, app in enumerate(APPS):
        write(f"apps/{app['slug']}.html", build_app(i))
    print(f"OK — {5 + len(APPS)} fichiers générés.")


if __name__ == "__main__":
    main()
