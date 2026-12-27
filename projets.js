// Un projet = un bloc. Les 4 premiers sont dans la barre du bas, les autres dans la grille « Tous les projets ».
const PROJETS = [
  {
    "nom": "Ipad2Screen",
    "texte": "Ton vieil iPad devient le tableau de bord de ton PC, et son deuxième écran tactile.",
    "lien": "https://github.com/MaXelDev/Ipad2Screen/releases/latest",
    "bouton": "Télécharger Ipad2Screen",
    "couleur": "#35d6c0",
    "icone": "<img class=\"\" src=\"m/i-ipad.webp\" alt=\"\" width=\"160\" height=\"160\">",
    "objet": "<div class=\"ipad\"><img src=\"m/ipad.webp\" alt=\"Le tableau de bord sur l’iPad\"></div>"
  },
  {
    "nom": "NeXus",
    "texte": "Tes tâches, tes mails, la météo et tes applis sur un seul écran, qui part quand tu appuies sur Échap.",
    "lien": "https://github.com/MaXelDev/nexus/releases/latest",
    "bouton": "Télécharger NeXus",
    "couleur": "#8ab4f8",
    "icone": "<img class=\"n\" src=\"m/i-nexus.png\" alt=\"\" width=\"128\" height=\"128\">",
    "objet": "<div class=\"ecran\"><img class=\"fond\" src=\"m/nexus.webp\" alt=\"NeXus ouvert sur un PC\"><i></i></div>"
  },
  {
    "nom": "Cheat Claude",
    "texte": "Une touche, et Claude voit ton écran. Sa réponse arrive en notification, et dans le chat.",
    "lien": "https://github.com/MaXelDev/cheat-claude/releases/latest",
    "bouton": "Télécharger Cheat Claude",
    "couleur": "#ff9d6c",
    "icone": "<svg viewBox=\"-50 -50 100 100\" aria-hidden=\"true\"><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(0.0)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(32.7)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(65.5)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(98.2)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(130.9)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(163.6)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(196.4)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(229.1)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(261.8)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(294.5)\"/><path d=\"M0 -9V-42\" stroke=\"#ff9d6c\" stroke-width=\"9\" stroke-linecap=\"round\" transform=\"rotate(327.3)\"/></svg>",
    "objet": "<div class=\"duo\"><div class=\"ecran\"><img src=\"m/cheat-qcm.webp\" alt=\"Un QCM de réseaux ouvert sur un PC\" width=\"1000\" height=\"547\"><i></i></div><img class=\"fen\" src=\"m/cheat-chat.webp\" alt=\"La fenêtre de Cheat Claude répond : réponse B, DNS\" width=\"440\" height=\"540\"></div>"
  },
  {
    "nom": "Mes skills",
    "texte": "Les skills Claude Code que j’utilise, dont celui qui travaille pendant que je dors.",
    "lien": "https://github.com/MaXelDev/claude-skills",
    "bouton": "Voir les skills",
    "couleur": "#a78bfa",
    "icone": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.200\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M20 14.500A8.500 8.500 0 1 1 9.500 4 7 7 0 0 0 20 14.500z\"/></svg>",
    "objet": "<div class=\"term\"><div><em>/night</em> <span>travaille la nuit</span></div><div><em>/memoire</em> <span>se souvient</span></div><div><em>/reel</em> <span>fait la vidéo</span></div><div><em>/buffer</em> <span>la publie</span></div></div>"
  }
];
