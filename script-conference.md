# Script oral — Google I/O Extended Lomé

**Irin BANAKINAO · Samedi 25 juillet 2026 · Djanta Tech Hub**  
**18 diapos · ~25–30 min + questions**

### Avant de commencer
- Ouvre `index.html` (avec le dossier `images/` et les logos à côté).
- Navigation : ← → ou swipe · **F** = plein écran.
- Présentation en ligne : https://google-io-2026-presentation.vercel.app/
- Portfolio : https://iybana.me/
- Pas de démo live obligatoire. Parle simplement. Regarde le public.

---

## 1. Bienvenue (0:00 – 1:00)

**Dites :** Bonsoir à tous, merci d’être là. Avant qu’on commence : sortez votre téléphone et scannez le QR code. Comme ça, vous suivez la présentation avec moi, et vous pourrez la revoir plus tard.

*(Laisse 20–30 secondes pour scanner.)*

**Puis :** On y va.

---

## 2. Titre (1:00 – 2:00)

**Dites :** Je m’appelle Irin BANAKINAO. Je suis ingénieur logiciel ici à Lomé, co-fondateur de Laitify, ambassadeur RodiumAI.

Ce soir, on répond à une question simple : **pourquoi certaines machines exécutent l’IA plus rapidement que d’autres ?**

Au programme : le CPU, le GPU, le NPU, la mémoire — puis le choix entre local et cloud, avec Gemini, Gemma et Ollama.

---

## 3. Le constat (2:00 – 3:30)

**Dites :** Imaginez : deux téléphones. Mode avion. Pas d’Internet. On pose la même question.

L’un met environ 6 secondes. L’autre répond en moins d’une seconde.

**Public :** « À votre avis, pourquoi ? » Prenez 2–3 réponses (marque, prix, app…). Ne validez pas encore.

**Puis :** Ce n’est ni la marque, ni le prix. C’est ce qui calcule à l’intérieur.

---

## 4. Le plan (3:30 – 4:30)

**Dites :** Deux idées simples à retenir.

**Un :** le matériel — CPU, GPU, NPU, mémoire.  
**Deux :** le lieu — sur votre appareil (local) ou chez Google (cloud).

Quand on comprend ça, la vitesse de l’IA devient plus claire.

---

## 5. CPU (4:30 – 6:30)

**Dites :** Le CPU, c’est le chef. Il sait tout faire — mais une chose après l’autre.

Il est fort pour Chrome, Android, vos apps.  
Il est moins fort pour l’IA, quand il faut refaire le même calcul des millions de fois.

Sans lui, rien ne démarre. Mais tout seul, ce n’est pas le meilleur pour Gemma ou Gemini.

**Où :** partout — PC, Pixel, MacBook, serveurs.

---

## 6. GPU (6:30 – 8:30)

**Dites :** Le GPU, c’est une armée de petits cœurs. Chacun est simple. Tous ensemble, ils vont très vite.

Au départ : les jeux vidéo.  
Pour l’IA : le même principe sert à entraîner Gemini.  
Le défaut : ça consomme et ça chauffe.

**Où :** intégré dans beaucoup de PC ; dédié dans le gaming, le montage, les serveurs.

---

## 7. NPU (8:30 – 11:00)

**Dites :** Le NPU, c’est le spécialiste. Il ne fait qu’une chose : l’IA. Et il est doux avec la batterie.

Côté Google : Gemini Nano sur Pixel — même hors ligne.  
Côté MacBook : les puces Apple ont aussi un spécialiste IA.  
Repère : les PC Copilot+ demandent un NPU assez puissant (plus de 40 TOPS).

**Où :** Pixel, PC « IA », MacBook récents. Rare sur les vieux PC.

---

## 8. Mémoire (11:00 – 13:00)

**Dites :** Même avec une bonne puce : si le modèle ne rentre pas en mémoire, tout devient lent.

La RAM, c’est l’espace de travail.  
Sur MacBook Apple, les puces partagent la même mémoire rapide.  
Pour Ollama et Gemma : plus le modèle est gros, plus il faut de mémoire. C’est souvent le vrai frein.

---

## 9. Synthèse (13:00 – 14:00)

**Dites :** Quatre pièces : CPU, GPU, NPU, mémoire.

Ils travaillent ensemble.  
Et si le modèle ne rentre pas en mémoire, aucune puce ne sauve la vitesse.

---

## 10. Local ou cloud (14:00 – 15:30)

**Dites :** Deux mondes.

**Local** — Gemini Nano, Gemma : données chez vous, possible hors ligne. Limite = votre appareil.  
**Cloud** — Gemini, AI Studio, Colab : très puissant, mais il faut Internet, et les données partent sur le réseau.

---

## 11. Connexion (15:30 – 17:00)

**Dites :** À Lomé, on le connaît : Wi‑Fi qui coupe, 4G lente, forfait qui finit.

Si l’IA est 100 % cloud, elle devient imprévisible.  
Avec Nano ou Gemma en local, ça continue sans Internet, avec moins de data.

Le bon mélange : bon réseau → cloud. Mauvais réseau ou données sensibles → local.

---

## 12. Gemini / Nano / Gemma (17:00 – 18:30)

**Dites :** Trois noms, trois rôles.

- **Gemini** : l’IA cloud de Google.  
- **Gemini Nano** : sur le téléphone, souvent Pixel.  
- **Gemma** : modèles ouverts, à faire tourner chez vous avec Ollama.

En court : cloud · téléphone · PC/Mac.

---

## 13. Ollama (18:30 – 20:00)

**Dites :** Ollama sert à faire tourner un modèle d’IA sur votre machine.

Ça marche avec Gemma.  
On voit clairement l’effet du CPU, du GPU et de la mémoire.  
Sur MacBook récent, c’est souvent très fluide.

En quelques minutes, on voit l’effet réel de son matériel sur la vitesse de l’IA.

---

## 14. Pratique — trois étapes (20:00 – 21:30)

**Dites :** Voici trois étapes simples pour tester.

1. Installez Ollama sur ollama.com.  
2. Lancez : `ollama run gemma2` (ou une version plus petite si peu de mémoire).  
3. Observez : vitesse, chaleur, confort — et comparez avec Gemini dans le navigateur.

L’idée : relier ce que vous observez au CPU, au GPU, au NPU et à la mémoire.

---

## 15. Votre choix (21:30 – 23:00)

**Dites :** Une question : à quoi voulez-vous vraiment utiliser l’IA ?

- Vie privée / hors ligne / mobile → **local**  
- Découvrir / puissance → **cloud**  
- Le plus courant → **un peu des deux**

---

## 16. À retenir (23:00 – 24:00)

**Dites :** À retenir :

Matériel : CPU, GPU, NPU, mémoire.  
Lieu : Gemini, Nano, Gemma — souvent un mélange.  
Et la vitesse dépend de la tâche, de la puce, de la mémoire, et d’où ça tourne.

---

## 17. Questions (24:00 – …)

**Dites :** À vous. Posez vos questions — je vous écoute.

---

## 18. Merci

**Dites :** Merci beaucoup. Scannez le QR : tout est sur mon portfolio, iybana.me. Bonne soirée — et testez Ollama avec Gemma !

---

## FAQ (pense-bête)

| Question | Réponse courte |
|----------|----------------|
| Gemma est trop lent | Prenez une version plus petite, ou plus de RAM. |
| J’ai Gemini Nano sur mon Android ? | Surtout sur Pixel / appareils compatibles. |
| MacBook ou PC pour Ollama ? | MacBook Apple récent est souvent plus confortable (mémoire partagée). |
| Cloud ou local ? | Cloud pour démarrer. Local si Internet est mauvais ou si les données sont sensibles. |
| Le NPU remplace le GPU ? | Non pour entraîner les gros modèles. Oui pour l’IA du quotidien sur batterie. |
