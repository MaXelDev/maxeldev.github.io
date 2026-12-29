// English texts of projets.js, in the same order. Loaded by en.html only.
[
  ["Your old iPad becomes a dashboard for your PC, and its second touch screen.", "Discover Ipad2Screen", "ipad2screen-en.html", "The dashboard on the iPad"],
  ["Your tasks, mail, weather and apps on a single screen, gone when you press Escape.", "Discover NeXus", "nexus-en.html", "NeXus open on a PC"],
  ["One key, and Claude sees your screen. The answer comes as a notification, and in the chat.", "Discover Cheat Claude", "cheat-claude-en.html"],
  ["The Claude Code skills I use, including the one that works while I sleep.", "See the skills", "skills-en.html"]
].forEach(([texte, bouton, lien, alt], i) => {
  const p = Object.assign(PROJETS[i], {texte, bouton, lien});
  if (alt) p.objet = p.objet.replace(/alt="[^"]*"/, `alt="${alt}"`);
});
Object.assign(PROJETS[2], {objet: PROJETS[2].objet.replace("Un QCM de réseaux ouvert sur un PC", "A networking quiz open on a PC").replace("La fenêtre de Cheat Claude répond : réponse B, DNS", "The Cheat Claude window answers: B, DNS")});
Object.assign(PROJETS[3], {nom: "My skills", objet: PROJETS[3].objet.replace("travaille la nuit", "works at night").replace("se souvient", "remembers").replace("fait la vidéo", "makes the video").replace("la publie", "posts it")});
