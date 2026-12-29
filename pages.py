#!/usr/bin/env python3
"""Writes the app pages (French and English) and the English skills page. Run it after editing the texts below.
The home page has no English file to maintain: en.html is index.html with projets-en.js on top."""
import html, re
from pathlib import Path

HERE = Path(__file__).parent
SITE = "https://maxeldev.github.io/"
GH = "https://github.com/MaXelDev/"
e = html.escape
skills = (HERE / "skills.html").read_text()
ICON = re.search(r'<link rel="icon"[^>]*>', skills)[0]
NAV = re.search(r'(<nav class="reseaux"[^>]*>)(.*?)</nav>', skills, re.S)
SOCIAL = NAV[2] if 'hreflang' not in NAV[2] else re.sub(r'<a [^>]*hreflang.*?</a>', '', NAV[2])
L = {"fr": dict(net="Mes réseaux", what="Ce que ça fait", need="Ce qu’il te faut", how="Installer", code="Voir le code", all="Toutes mes applis", other=("en", "EN", "English version"), home="./"),
     "en": dict(net="My profiles", what="What it does", need="What you need", how="Install", code="See the code", all="All my apps", other=("fr", "FR", "Version française"), home="en.html")}

APPS = {
  "ipad2screen": dict(name="Ipad2Screen", repo="Ipad2Screen", img=[("m/ipad.webp", 1100, 825), ("m/studio.webp", 1200, 711)], fr=dict(
    lead="Ton vieil iPad devient le tableau de bord de ton PC, par un simple câble. Et sur Fedora, son deuxième écran tactile.",
    button=("Télécharger Ipad2Screen", "releases/latest"),
    alt=["Le tableau de bord sur l’iPad : heure, musique, mesures du PC, tâches", "Le Studio : les cartes à gauche, l’aperçu de l’iPad à droite"],
    cap=["Données inventées.", "Le Studio : tu glisses les cartes, l’iPad suit en direct."],
    does=[("Ton PC d’un coup d’œil", "Heure, météo, musique, processeur, mémoire, réseau. Et si tu veux : tâches Notion, mails urgents, agenda, quota Claude."),
          ("Des boutons à toi", "Un appui sur l’iPad lance une appli ou une commande sur le PC."),
          ("Discord et bruitages", "Qui parle, ton micro, ton casque, et tes sons à portée de doigt."),
          ("Tout à la souris", "Pages, cartes, couleurs : tout se règle dans le Studio, sans toucher à un fichier."),
          ("Tout par le câble", "Ni Wi-Fi, ni compte Apple, ni Mac.")],
    need="Un iPad 2 sous iOS 9.3.5, jailbreaké, et un PC sous Windows 11 ou Fedora avec GNOME. D’autres vieux iPad 32 bits peuvent marcher, mais je ne les ai pas essayés. Le jailbreak est la partie longue, et il se fait à tes risques : n’utilise pas un iPad qui contient des données importantes.",
    how=[("Prépare l’iPad", "Une seule fois : jailbreak, puis deux petits outils dans Cydia. Le guide te donne chaque étape.", None),
         ("Installe la partie PC", "Un installateur pour Windows, une archive pour Fedora.", None),
         ("Copie l’appli sur l’iPad", "Depuis le PC, une seule fois. Ensuite, tu branches et ça marche.", None)],
    guide=("Suivre le guide complet", "#installation--dans-lordre")), en=dict(
    lead="Your old iPad becomes a dashboard for your PC, over a simple cable. On Fedora, it is also a second touch screen.",
    button=("Download Ipad2Screen", "releases/latest"),
    alt=["The dashboard on the iPad: time, music, PC readings, tasks", "The Studio: cards on the left, iPad preview on the right"],
    cap=["Made-up data.", "The Studio: drag the cards, the iPad follows live."],
    does=[("Your PC at a glance", "Time, weather, music, processor, memory, network. If you want: Notion tasks, urgent mail, calendar, Claude quota."),
          ("Your own buttons", "One tap on the iPad starts an app or a command on the PC."),
          ("Discord and sounds", "Who is talking, your mic, your headset, and your sounds within reach."),
          ("All with the mouse", "Pages, cards, colours: everything is set in the Studio, without editing a file."),
          ("All over the cable", "No Wi-Fi, no Apple account, no Mac.")],
    need="An iPad 2 on iOS 9.3.5, jailbroken, and a PC on Windows 11 or Fedora with GNOME. Other old 32-bit iPads may work, but I have not tried them. The jailbreak is the long part, and it is at your own risk: do not use an iPad that holds important data. The app and its guide are in French.",
    how=[("Prepare the iPad", "Only once: jailbreak, then two small tools in Cydia. The guide gives every step.", None),
         ("Install the PC side", "An installer for Windows, an archive for Fedora.", None),
         ("Copy the app to the iPad", "From the PC, only once. After that, plug it in and it works.", None)],
    guide=("Follow the full guide (French)", "#installation--dans-lordre"))),
  "nexus": dict(name="NeXus", repo="nexus", img=[("m/nexus.webp", 1200, 675), ("m/nexus-mobile.webp", 640, 1088)], fr=dict(
    lead="Tes tâches, tes mails, la météo et tes applis sur un seul écran. Un raccourci l’ouvre, Échap le ferme.",
    button=("Télécharger NeXus", "releases/latest"),
    alt=["NeXus ouvert en plein écran sur un PC", "NeXus sur un téléphone : tâches, météo, tram, mails"],
    cap=["Données inventées.", "La version Android, facultative."],
    does=[("Ta journée", "Tâches Notion, prochain examen, mails urgents, météo, prochains trams."),
          ("Tes applis", "Une grille avec leurs vraies icônes, et des boutons pour tes commandes."),
          ("Ton quota Claude", "Ce qu’il te reste sur la session et sur la semaine."),
          ("Presque rien au repos", "Caché, il ne rafraîchit rien : environ 150 Mo de mémoire et moins de 0,1 % du processeur chez moi."),
          ("Sur ton téléphone", "Le même résumé sur Android. Tu perds le téléphone ? Tu coupes son accès depuis le PC.")],
    need="Un PC sous Fedora avec GNOME. Chaque carte est facultative : branche seulement les services que tu utilises. Pour le téléphone, il faut Android 8 ou plus et un compte Cloudflare gratuit.",
    how=[("Télécharge le fichier .rpm", "Il est dans la dernière version, sur GitHub.", None),
         ("Installe-le", "Depuis le dossier des téléchargements :", "sudo dnf install ./nexus-*.x86_64.rpm"),
         ("Appuie sur Super + ²", "C’est la touche au-dessus de Tab. Le raccourci est créé tout seul.", None)],
    guide=("Régler les cartes et le téléphone", "#readme")), en=dict(
    lead="Your tasks, mail, weather and apps on a single screen. One shortcut opens it, Escape closes it.",
    button=("Download NeXus", "releases/latest"),
    alt=["NeXus open in full screen on a PC", "NeXus on a phone: tasks, weather, tram, mail"],
    cap=["Made-up data.", "The Android version, optional."],
    does=[("Your day", "Notion tasks, next exam, urgent mail, weather, next departures."),
          ("Your apps", "A grid with their real icons, and buttons for your commands."),
          ("Your Claude quota", "What is left for the session and for the week."),
          ("Almost nothing when idle", "Hidden, it refreshes nothing: about 150 MB of memory and under 0.1% of the processor on my PC."),
          ("On your phone", "The same summary on Android. Lost your phone? Cut its access from the PC.")],
    need="A PC on Fedora with GNOME. Every card is optional: connect only the services you use. For the phone, you need Android 8 or later and a free Cloudflare account. The app is in French.",
    how=[("Download the .rpm file", "It is in the latest release, on GitHub.", None),
         ("Install it", "From your downloads folder:", "sudo dnf install ./nexus-*.x86_64.rpm"),
         ("Press Super + the key above Tab", "The shortcut is created for you.", None)],
    guide=("Set up the cards and the phone", "#readme"))),
  "cheat-claude": dict(name="Cheat Claude", repo="cheat-claude", img=[("m/cheat-qcm.webp", 1000, 547), ("m/cheat-chat.webp", 440, 540)], fr=dict(
    lead="Une touche, et Claude voit ton écran. Sa réponse arrive en notification, et dans le chat.",
    button=("Pour Windows", "releases/tag/v0.1.1"), second=("Pour Ubuntu et Debian", "releases/latest"),
    alt=["Un QCM de réseaux ouvert sur un PC", "La fenêtre de Cheat Claude répond : réponse B, DNS"],
    cap=["Tu es bloqué ? Alt + S.", "La réponse, et la suite de la conversation."],
    does=[("Alt + S", "Tout l’écran part à Claude."), ("Alt + Z", "Seulement la zone que tu dessines."), ("Alt + C", "Ouvre le chat pour continuer la conversation."),
          ("Pas de clé à acheter", "Il utilise ton abonnement Claude Code, et ton quota."),
          ("Historique", "Sur Linux, tes anciennes conversations restent avec leurs captures.")],
    need="Claude Code, installé et connecté, sur Windows 11 ou sur Linux avec GNOME (Fedora, Ubuntu 24.04, Debian 13 ou plus récent). Tes captures sont envoyées à Claude : vérifie ce qu’il y a à l’écran avant d’appuyer.",
    how=[("Windows", "Lance cheat-claude.exe une fois. Il reste caché, et il démarre ensuite avec le PC.", None),
         ("Ubuntu et Debian", "Installe le paquet, puis ferme ta session et rouvre-la.", "sudo apt install ./cheat-claude_*_amd64.deb"),
         ("Fedora", "Installe depuis le code : le guide donne les deux commandes.", None)],
    guide=("Lire le guide (anglais)", "#readme")), en=dict(
    lead="One key, and Claude sees your screen. The answer pops up as a notification, and in the chat.",
    button=("For Windows", "releases/tag/v0.1.1"), second=("For Ubuntu and Debian", "releases/latest"),
    alt=["A networking quiz open on a PC", "The Cheat Claude window answers: B, DNS"],
    cap=["Stuck? Alt + S.", "The answer, and the rest of the conversation."],
    does=[("Alt + S", "Sends the whole screen to Claude."), ("Alt + Z", "Only the area you draw."), ("Alt + C", "Opens the chat to keep talking."),
          ("No key to buy", "It uses your Claude Code subscription, and its quota."),
          ("History", "On Linux, old conversations are kept with their screenshots.")],
    need="Claude Code, installed and logged in, on Windows 11 or on Linux with GNOME (Fedora, Ubuntu 24.04, Debian 13 or later). Your screenshots are sent to Claude: check what is on screen before you press the key. The app is in French.",
    how=[("Windows", "Run cheat-claude.exe once. It stays hidden, then starts with the PC.", None),
         ("Ubuntu and Debian", "Install the package, then log out and back in.", "sudo apt install ./cheat-claude_*_amd64.deb"),
         ("Fedora", "Install from source: the guide gives both commands.", None)],
    guide=("Read the guide", "#readme"))),
}


def switch(lang, files):
    code, short, label = L[lang]["other"]
    return f'<a class="langue" href="{files[code]}" hreflang="{code}" lang="{code}" aria-label="{label}">{short}</a>'


def head(lang, title, desc, files, css):
    alt = "".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{v}">' for k, v in files.items())
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'self\'; img-src \'self\' data:; font-src \'self\'; base-uri \'none\'; form-action \'none\'">'
            f'<meta name="referrer" content="no-referrer"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#07090d"><title>{e(title)}</title>'
            f'<meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}{files[lang]}">{alt}{ICON}'
            f'<link rel="stylesheet" href="base.css"><link rel="stylesheet" href="{css}"></head>')


def app(slug, a, lang):
    t, x = L[lang], a[lang]
    files = {"fr": f"{slug}.html", "en": f"{slug}-en.html"}
    repo = GH + a["repo"]
    fig = lambda i: f'<figure><img src="{a["img"][i][0]}" width="{a["img"][i][1]}" height="{a["img"][i][2]}" alt="{e(x["alt"][i])}"{" loading=lazy" if i else ""}><figcaption>{e(x["cap"][i])}</figcaption></figure>'
    link = lambda c, l: f'<a class="{c}" href="{repo}/{l[1]}">{e(l[0])}</a>'
    second = link("bouton", x["second"]) if "second" in x else ""
    steps = "".join(f'<li><h3>{e(h)}</h3><p>{e(p)}</p>' + (f'<pre tabindex="0"><code>{e(c)}</code></pre>' if c else "") + "</li>" for h, p, c in x["how"])
    return (head(lang, f'{a["name"]} · MaXelDev', x["lead"], files, "app.css") +
            f'<body class="{slug}"><header><a class="marque" href="{t["home"]}">MaXelDev</a><nav class="reseaux" aria-label="{t["net"]}">{switch(lang, files)}{SOCIAL}</nav></header>'
            f'<main><h1>{a["name"]}</h1><p class="chapo">{e(x["lead"])}</p><div class="actions">{link("bouton", x["button"])}{second}<a class="lien" href="{repo}">{t["code"]}</a></div>{fig(0)}'
            f'<section><h2>{t["what"]}</h2><ul>' + "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in x["does"]) + f'</ul></section>{fig(1)}'
            f'<section class="faut"><h2>{t["need"]}</h2><p>{e(x["need"])}</p></section>'
            f'<section><h2>{t["how"]}</h2><ol>{steps}</ol><p><a class="lien" href="{repo}{x["guide"][1]}">{e(x["guide"][0])}</a></p></section></main>'
            f'<footer><a class="lien" href="{t["home"]}">{t["all"]}</a></footer></body></html>\n')


# French text of skills.html -> English. A sentence missing here stops the script.
SKILLS = {
  "Les skills Claude Code que j’utilise, classés par usage, avec la commande pour les installer.": "The Claude Code skills I use, sorted by purpose, with the command to install them.",
  "Skills Claude Code · MaXelDev": "Claude Code skills · MaXelDev", "Mes réseaux": "My profiles", "Mes skills": "My skills", 'aria-label="Usages"': 'aria-label="Purposes"',
  "Un skill, c’est une fiche que Claude Code lit quand il en a besoin. Tu l’installes une fois, il s’en sert tout seul.": "A skill is a note that Claude Code reads when it needs it. Install it once, and Claude uses it on its own.",
  "Vidéos et réseaux": "Videos and social media", "Mémoire et autonomie": "Memory and autonomy", "Sites web": "Websites", "Code et données": "Code and data",
  "Le plus simple : demande à Claude": "The easy way: ask Claude", "Ouvre Claude Code et envoie-lui cette phrase, avec le nom du skill que tu veux.": "Open Claude Code and send it this sentence, with the name of the skill you want.",
  "Lis puis installe le skill night de": "Read, then install the night skill from",
  "Relance ensuite Claude Code et tape": "Then restart Claude Code and type", "Avant d’installer un skill, d’ici ou d’ailleurs, lis ce qu’il fait.": "Before installing a skill, from here or elsewhere, read what it does. My own skills are written in French.",
  "De l’idée à la publication, puis aux chiffres.": "From the idea to the post, then to the numbers.",
  "Tu colles un lien TikTok. Claude te rend les paroles, les textes à l’écran, le montage et l’accroche.": "Paste a TikTok link. Claude gives you the words, the on-screen text, the editing and the hook.",
  "Tu donnes un sujet. Tu reçois une vidéo verticale avec voix, sous-titres mot à mot et animation.": "Give it a topic. You get a vertical video with a French voice, word-by-word subtitles and animation.",
  "Programme tes vidéos sur tes réseaux, seulement après ton « oui », puis lit tes statistiques.": "Schedules your videos on your networks, only after your “yes”, then reads your statistics.",
  "Claude se souvient, et avance sans toi.": "Claude remembers, and moves forward without you.",
  "Tes préférences et tes projets, gardés d’une session à l’autre dans de simples fichiers texte.": "Your preferences and projects, kept from one session to the next in plain text files.",
  "Tu vas dormir, Claude continue ta liste. Il surveille ton quota, s’arrête proprement et reprend seul.": "You go to sleep, Claude works through your list. It watches your quota, stops cleanly and resumes on its own.",
  "Pour que ta page ne ressemble pas à toutes les autres.": "So your page does not look like all the others.",
  "Donne un vrai style à ta page, au lieu d’un modèle tout fait.": "Gives your page a real style, instead of a ready-made template.",
  "Des gestes et des mouvements fluides, à la manière d’Apple.": "Fluid gestures and motion, the Apple way.", "Les animations : bases, enchaînements, effets au défilement.": "Animation: basics, sequences, scroll effects.",
  "Le contrôle final : lisibilité, clavier, formulaires.": "The final check: legibility, keyboard, forms.", "Part d’une appli que tu aimes pour construire la tienne.": "Starts from an app you like to build your own.",
  "Pour coder moins et trouver plus vite.": "To code less and find things faster.", "Trouve une API gratuite et l’appelle : météo, trams, devises.": "Finds a free API and calls it: weather, trams, currencies.",
  "Empêche Claude d’écrire du code inutile.": "Stops Claude from writing useless code.", "Transforme ton projet en carte que Claude sait lire.": "Turns your project into a map Claude can read.",
  "Lit YouTube, Reddit ou GitHub pour toi.": "Reads YouTube, Reddit or GitHub for you.", "Tout le dépôt sur GitHub": "The whole repository on GitHub",
  "Il faut uv et ffmpeg.": "Needs uv and ffmpeg.", "Il faut Linux, uv, Node.js, ffmpeg, jq, Chrome, 6 Go de mémoire libre.": "Needs Linux, uv, Node.js, ffmpeg, jq, Chrome and 6 GB of free memory.",
  "Il faut un compte Buffer (gratuit) et curl.": "Needs a (free) Buffer account and curl.", "Il faut git, si tu veux synchroniser tes appareils.": "Needs git, if you want to sync your devices.",
  "Il faut Python 3 et Linux (macOS pas testé).": "Needs Python 3 and Linux (macOS not tested).", "Il faut Node.js.": "Needs Node.js.", "Il faut curl.": "Needs curl.",
  "<summary>Installer</summary>": "<summary>Install</summary>", "Voir et installer<": "See and install<", "Voir le skill<": "See the skill<", 'class="de">par moi<': 'class="de">by me<', 'class="de">par ': 'class="de">by ',
}


def both_ways(page, lang, files):
    """Adds the language link and the hreflang tags to a hand-written page (only once)."""
    page = re.sub(r'<a class="langue".*?</a>|<link rel="alternate"[^>]*>', "", page)
    page = re.sub(r'(<nav class="reseaux"[^>]*>)', lambda m: m[1] + switch(lang, files), page, count=1)
    return page.replace('<link rel="icon"', "".join(f'<link rel="alternate" hreflang="{k}" href="{SITE}{v}">' for k, v in files.items()) + '<link rel="icon"', 1)


def translate(page, words):
    for fr, en in sorted(words.items(), key=lambda w: -len(w[0])):
        assert fr in page, f"not found: {fr}"
        page = page.replace(fr, en)
    return page.replace('<html lang="fr">', '<html lang="en">')


def main():
    for slug, a in APPS.items():
        for lang, end in (("fr", ""), ("en", "-en")):
            (HERE / f"{slug}{end}.html").write_text(app(slug, a, lang))
    files = {"fr": "skills.html", "en": "skills-en.html"}
    fr = both_ways(skills, "fr", files)
    (HERE / "skills.html").write_text(fr)
    en = translate(fr, SKILLS).replace(SITE + 'skills.html"><link rel="alternate" hreflang="fr"', SITE + 'skills-en.html"><link rel="alternate" hreflang="fr"').replace('class="marque" href="./"', 'class="marque" href="en.html"')
    (HERE / "skills-en.html").write_text(both_ways(en, "en", files))
    files = {"fr": "", "en": "en.html"}
    index = both_ways((HERE / "index.html").read_text(), "fr", {**files, "fr": "./"}).replace(SITE + "./", SITE)
    (HERE / "index.html").write_text(index)
    en = translate(index, {"Mes applis gratuites et open source, et mes skills Claude Code.": "My free, open source apps, and my Claude Code skills.", "Mes réseaux": "My profiles", 'aria-label="Projets"': 'aria-label="Projects"', "Tous les projets": "All projects", "Fermer": "Close",
                           '<script src="projets.js"></script>': '<script src="projets.js"></script><script src="projets-en.js"></script>', f'og:url" content="{SITE}"': f'og:url" content="{SITE}en.html"'})
    (HERE / "en.html").write_text(both_ways(en, "en", {**files, "fr": "./"}).replace(SITE + "./", SITE))


main()
