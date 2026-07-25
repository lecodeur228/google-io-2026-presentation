# Script oral — Google I/O Extended Lomé

**Irin BANAKINAO · Samedi 25 juillet 2026 · Djanta Tech Hub**  
**21 diapos · ~25–30 min + questions**

### Comment utiliser ce script
- Ce n’est **pas** un texte à lire mot à mot. Ce sont des **repères** : tu regardes la diapo, tu dis l’idée avec tes mots.
- Si tu bloques sur un mot technique → regarde le **mini-glossaire** en bas.
- Si tu manques de temps → saute les parties marquées *(optionnel)*.
- Navigation : ← → ou swipe · **F** = plein écran.
- Lien public : https://google-io-2026-presentation.vercel.app/
- Portfolio : https://iybana.me/
- Téléchargements : `presentation.pdf` et `presentation.pptx` (boutons sur la 1ʳᵉ diapo + icône ↓ dans la barre). Pour régénérer après une modif du HTML : `.venv/bin/python export_deck.py`

---

## 1. Bienvenue (0:00 – 1:00)

**Tu peux dire :**  
Bonsoir à tous, merci d’être là ce soir.  
Avant qu’on commence : sortez votre téléphone, scannez le QR. Comme ça vous suivez avec moi, et vous pourrez revoir ça plus tard.

*(Laisse 20–30 secondes. Attends que des gens scannent.)*

**Puis :** Allez, on démarre.

---

## 2. Titre (1:00 – 2:00)

**Tu peux dire :**  
Moi c’est Irin BANAKINAO. Je suis ingénieur logiciel ici à Lomé, co-fondateur de Laitify, ambassadeur RodiumAI.

Ce soir, une question simple :  
**Pourquoi certaines machines font tourner l’IA plus vite que d’autres ?**

On va parler du CPU, du GPU, du NPU, de la mémoire — et aussi : est-ce que l’IA tourne chez toi (local) ou chez Google (cloud). Avec Gemini, Gemma et Ollama.

---

## 3. Le constat (2:00 – 3:30)

**Tu peux dire :**  
Imaginez deux téléphones. Mode avion. Pas d’Internet. Même question.

L’un met genre 6 secondes. L’autre répond en moins d’une seconde.

**Au public :** À votre avis, pourquoi ?  
*(Prends 2–3 réponses : « c’est la marque », « c’est cher », « c’est Android »… Ne dis pas encore la bonne réponse.)*

**Puis :** En vrai, ce n’est ni la marque, ni le prix.  
C’est **ce qui calcule à l’intérieur** — les puces.

---

## 4. Le plan (3:30 – 4:30)

**Tu peux dire :**  
Deux idées à garder ce soir.

**Un — le matériel :** CPU, GPU, NPU, mémoire.  
C’est ça qui décide si Gemma ou Gemini Nano marche bien chez toi.

**Deux — le lieu :**  
- **Local** = sur ton téléphone / ton PC  
- **Cloud** = sur les serveurs de Google (Gemini, AI Studio, Colab)

Quand tu comprends ça, la vitesse de l’IA devient plus claire.

---

## 5. CPU (4:30 – 6:30)

**Pour toi (comprendre) :**  
CPU = le « cerveau chef » de la machine. Il dirige tout. Fort pour le quotidien, moins fort quand l’IA demande des millions de calculs pareils.

**Tu peux dire :**  
Le CPU, c’est le chef. Il sait tout faire — mais **une chose après l’autre**.

Il est très bon pour Chrome, Android, WhatsApp, tout le quotidien.  
Pour l’IA, dès qu’il faut refaire le même calcul des millions de fois, il fatigue.

Sans lui, rien ne démarre.  
Mais tout seul, ce n’est pas le meilleur pour Gemma ou Gemini.

**Où on le trouve :** partout — PC, Pixel, MacBook, serveurs.

---

## 6. GPU (6:30 – 8:30)

**Pour toi (comprendre) :**  
GPU = carte / puce qui fait **beaucoup de petits calculs en même temps**. Au départ pour les jeux et les images. Aujourd’hui très utilisé pour entraîner l’IA.

**Tu peux dire :**  
Le GPU, c’est une armée de petits travailleurs.  
Chacun est simple. Tous ensemble, ils vont très vite.

Au départ : jeux vidéo, images à l’écran.  
Pour l’IA : le même principe sert à **entraîner** des modèles comme Gemini.

Le défaut : ça mange de l’énergie, ça chauffe.

**Où :**  
- **Intégré** dans beaucoup de PC (déjà dans la machine)  
- **Dédié** = une vraie carte à part (gaming, montage, serveurs)

---

## 7. NPU (8:30 – 11:00)

**Pour toi (comprendre) :**  
NPU = puce spécialisée **uniquement pour l’IA**. Moins polyvalente que le CPU, mais économe en batterie. Sur Pixel c’est lié à Gemini Nano. Sur Mac, Apple appelle ça Neural Engine.  
TOPS = unité pour dire « à quel point le NPU est puissant ». Pas besoin de détailler le chiffre — dis juste « assez puissant ».

**Tu peux dire :**  
Le NPU, c’est le spécialiste. Il ne fait presque qu’une chose : **l’IA**.  
Et il est doux avec la batterie.

Côté Google : Gemini Nano sur Pixel — même hors ligne.  
Côté MacBook : les puces Apple (M1, M2…) ont aussi un spécialiste IA.

Repère simple : les PC « Copilot+ » demandent un NPU assez costaud.

**Où :** Pixel, PC « IA », MacBook récents. Rare sur les vieux PC pas chers.

---

## 8. Mémoire (11:00 – 13:00)

**Pour toi (comprendre) :**  
RAM = mémoire de travail (pas le disque dur). Le modèle d’IA doit **tenir dedans**. Sinon la machine va chercher sur le disque → tout devient lent.  
Plus le modèle est gros, plus il faut de RAM.

**Tu peux dire :**  
Même avec une bonne puce : si le modèle ne rentre pas en mémoire, tout devient lent.

La RAM, c’est l’espace de travail.  
Sur MacBook Apple, CPU, GPU et spécialiste IA partagent souvent la même mémoire rapide — c’est confortable.

Pour Ollama / Gemma : plus le modèle est gros, plus il faut de mémoire.  
Souvent, **le vrai frein, c’est la RAM**, pas le CPU.

---

## 9. Synthèse (13:00 – 14:00)

**Tu peux dire :**  
Quatre pièces à retenir :

- CPU → dirige  
- GPU → beaucoup de calculs en même temps  
- NPU → IA du quotidien, batterie OK  
- Mémoire → décide si le modèle peut même démarrer

Si le modèle ne rentre pas en mémoire, **aucune puce ne sauve la vitesse**.

---

## 10. Local ou cloud (14:00 – 15:30)

**Pour toi (comprendre) :**  
Local = l’IA calcule sur **ta** machine.  
Cloud = l’IA calcule sur des **serveurs loin de toi** (chez Google).

**Tu peux dire :**  
Deux mondes.

**Local** — Gemini Nano, Gemma : les données restent chez toi, ça peut marcher hors ligne. Limite = la puissance de ton appareil.

**Cloud** — Gemini, AI Studio, Colab : très puissant, facile. Mais il faut Internet, et tes données passent sur le réseau.

---

## 11. Connexion (15:30 – 17:00)

**Tu peux dire :**  
À Lomé, on connaît ça : Wi‑Fi qui coupe, 4G lente, forfait qui finit.

Si ton IA est 100 % dans le cloud, elle devient imprévisible.  
Avec Nano ou Gemma en local : ça continue sans Internet, moins de data, plus de contrôle sur tes fichiers.

Le bon mélange :  
- Bon réseau → Gemini / AI Studio  
- Mauvais réseau ou données sensibles → local

Ce n’est pas « anti-cloud ». On adapte l’outil au terrain.

---

## 12. Gemini / Nano / Gemma (17:00 – 18:30)

**Pour toi (comprendre) :**  
Trois noms qui se ressemblent, trois jobs différents. Ne les mélange pas.

**Tu peux dire :**  
Trois noms proches, trois usages différents.

- **Gemini** → l’IA cloud de Google (app, web, AI Studio)  
- **Gemini Nano** → version sur le téléphone (souvent Pixel), hors ligne possible  
- **Gemma** → modèles ouverts de Google, à faire tourner chez toi avec Ollama

En court : **cloud · téléphone · PC/Mac**.

---

## 13. Ollama (18:30 – 20:00)

**Pour toi (comprendre) :**  
Ollama = outil gratuit qui **installe et lance** un modèle d’IA sur ton PC/Mac. Tu poses des questions, les réponses restent sur ta machine.

**Tu peux dire :**  
Ollama, c’est simple : tu installes un modèle sur ta machine, et tu lui parles.  
Les réponses restent chez toi.

Ça marche avec Gemma.  
Et là, tu **vois** vraiment l’effet du CPU, du GPU et de la mémoire.  
Sur MacBook Apple récent, c’est souvent très fluide.

En quelques minutes, tu sens la différence selon ton matériel.

---

## 14. Pratique — trois étapes (20:00 – 21:30)

**Tu peux dire :**  
Trois étapes pour tester chez vous — pas besoin de le faire en live ce soir.

1. Allez sur **ollama.com**, installez (Windows, Mac ou Linux).  
2. Dans le terminal : `ollama run gemma2`  
   *(Si peu de mémoire → prenez une version plus petite de Gemma.)*  
3. Regardez : vitesse, chaleur, confort. Comparez avec Gemini dans le navigateur.

Ce que vous observez, ça vient directement du CPU, du GPU, du NPU et de la mémoire.

---

## 15. Quelle machine (21:30 – 23:00) — *dev*

**Tu peux dire :**  
Pour les développeurs : quelle machine ?

Regardez surtout la **RAM** :

| RAM | En vrai |
|-----|---------|
| ~8 Go | Petit modèle seulement — OK pour tester |
| ~16 Go | Le bon niveau pour Gemma / Ollama au quotidien |
| 32 Go+ | Plus de marge, plus gros modèles |

- **MacBook Apple récent** → très bon en local  
- **PC + GPU dédié** → mieux pour le calcul lourd  
- **NPU** → aide le quotidien (Nano), **pas** l’entraînement des gros modèles

---

## 16. Entraîner ≠ faire tourner (23:00 – 24:30) — *dev*

**Pour toi (comprendre) :**  
« Faire tourner » = utiliser un modèle déjà prêt (poser des questions) → on dit aussi **inférence**.  
« Entraîner » = apprendre / adapter un modèle (ça demande beaucoup de calcul) → presque toujours **cloud**.  
« Fine-tuner » = entraîner un peu un modèle déjà existant pour ton cas.

**Tu peux dire :**  
Attention au piège : **entraîner** et **faire tourner**, ce n’est pas la même chose.

- **Faire tourner** → poser des questions, tester une app → local OK (Ollama + Gemma, Nano sur Pixel)  
- **Entraîner / fine-tuner** → presque toujours le cloud : Colab, AI Studio, Vertex AI

Astuce : tu prototyypes en local, tu entraînes dans le cloud Google — surtout si le réseau ou le budget matériel est limité.

---

## 17. Stack locale (24:30 – 26:00) — *dev*

**Pour toi (comprendre) :**  
« Stack » = l’ensemble des outils que tu installes pour travailler.  
Hugging Face = site / libs pour télécharger des modèles.  
llama.cpp = outil pour faire tourner des modèles en local (souvent efficace).  
CUDA = techno NVIDIA pour utiliser le GPU sur PC.  
Metal = équivalent côté Apple (Mac).  
Docker = boîte isolée pour faire tourner un outil sans saloper ton PC *(optionnel)*.

**Tu peux dire :**  
Quoi installer pour tester chez soi ?

1. **Ollama** — le plus simple pour Gemma  
2. **Python + libs** — Hugging Face, llama.cpp, ou l’API d’Ollama dans ton code  
3. **Matériel** — assez de RAM d’abord ; GPU (CUDA) ou Metal sur Mac si tu as ; Docker en option

L’idée : voir le matériel en vrai, puis décider si Colab / Gemini est plus malin pour la suite.

---

## 18. Votre choix (26:00 – 27:00)

**Tu peux dire :**  
Une seule question : à quoi voulez-vous vraiment utiliser l’IA ?

- Vie privée / hors ligne / téléphone → **local**  
- Découvrir / avoir de la puissance → **cloud**  
- Le plus courant → **un peu des deux**

Les gros modèles dans le cloud Google ; le quotidien en local avec Gemma ou Nano. Les deux se complètent.

---

## 19. À retenir (27:00 – 28:00)

**Tu peux dire :**  
À retenir :

**Matériel :** CPU dirige · GPU calcule fort · NPU fait l’IA du quotidien · la mémoire décide si ça rentre.

**Produits Google :** Gemini (cloud) · Nano (téléphone) · Gemma (chez toi avec Ollama). Souvent un mélange.

Et surtout : **faire tourner ≠ entraîner**.

---

## 20. Questions (28:00 – …)

**Tu peux dire :**  
À vous. Posez vos questions — je vous écoute.

*(Si silence : « Une question qu’on me pose souvent : MacBook ou PC pour Ollama ? » → vois FAQ.)*

---

## 21. Merci

**Tu peux dire :**  
Merci beaucoup. Scannez le QR — tout est sur mon portfolio, iybana.me.  
Bonne soirée — et allez tester Ollama avec Gemma !

---

# Mini-glossaire (pour toi, avant / pendant)

Lis ça une fois. Tu n’as pas besoin de réciter ces définitions — juste les avoir claires dans la tête.

| Mot | En français simple |
|-----|--------------------|
| **IA** | Programme qui répond, suggère, génère du texte/images… |
| **Modèle** | « Le cerveau » de l’IA déjà entraîné (ex. Gemma, Gemini). Plus il est gros, plus il faut de mémoire. |
| **CPU** | Chef de la machine. Fait tout, une tâche après l’autre. |
| **GPU** | Armée de petits calculateurs. Fort pour jeux et pour entraîner l’IA. |
| **NPU** | Spécialiste IA sur la machine. Économe en batterie (Pixel, Mac récents…). |
| **RAM / mémoire** | Espace de travail immédiat. Si le modèle ne rentre pas → c’est lent. |
| **Local** | Ça tourne sur **ton** appareil. |
| **Cloud** | Ça tourne sur des **serveurs** (souvent Google). Besoin d’Internet. |
| **Inférence / faire tourner** | Utiliser un modèle déjà prêt (poser une question). |
| **Entraîner** | Faire apprendre un modèle. Très gourmand → souvent Colab / cloud. |
| **Fine-tuner** | Adapter un peu un modèle déjà existant à ton besoin. |
| **Gemini** | IA cloud de Google. |
| **Gemini Nano** | Petite version Gemini sur l’appareil (souvent Pixel). |
| **Gemma** | Modèles ouverts de Google, à lancer chez toi. |
| **Ollama** | Logiciel pour installer et parler à un modèle en local. |
| **Colab** | Notebook Google dans le navigateur, avec GPU cloud pour expérimenter. |
| **AI Studio** | Interface Google pour tester / brancher Gemini. |
| **Vertex AI** | Plateforme Google plus « pro / entreprise » pour l’IA. |
| **Apple Silicon** | Puces M1/M2/M3… des Mac récents (CPU+GPU+NPU ensemble). |
| **Neural Engine** | Le « NPU » d’Apple. |
| **TOPS** | Mesure de puissance du NPU. Plus c’est haut, plus c’est costaud. |
| **Stack** | Les outils que tu installes pour travailler (Ollama, Python…). |
| **API** | Façon de brancher un outil (ex. Ollama) dans ton code. |
| **Lib / bibliothèque** | Code prêt à réutiliser (ex. Hugging Face). |
| **Terminal / console** | Fenêtre où tu tapes des commandes (`ollama run gemma2`). |
| **CUDA** | Techno pour utiliser un GPU NVIDIA sur PC. |
| **Metal** | Techno Apple pour utiliser le GPU / accélération sur Mac. |
| **Docker** | Environnement isolé pour lancer un outil proprement *(optionnel)*. |
| **Hors ligne** | Sans Internet. |
| **Latence** | Le temps d’attente avant la réponse. Réseau lent = latence haute. |

---

# FAQ (si on te pose une question)

| Question | Réponse courte |
|----------|----------------|
| Gemma est trop lent | Prends une version plus petite, ou plus de RAM. |
| J’ai Gemini Nano sur mon Android ? | Surtout sur Pixel / appareils compatibles. |
| MacBook ou PC pour Ollama ? | MacBook Apple récent est souvent plus confortable. |
| Cloud ou local ? | Cloud pour démarrer. Local si Internet est mauvais ou données sensibles. |
| Le NPU remplace le GPU ? | Non pour entraîner les gros modèles. Oui pour l’IA du quotidien sur batterie. |
| Combien de RAM ? | 16 Go = bon départ. 8 Go = petit modèle. 32 Go = plus de marge. |
| Où entraîner ? | Colab / AI Studio / Vertex — pas besoin d’acheter un GPU cher pour commencer. |
| Quelle stack ? | Ollama d’abord, puis Python + libs si tu codes. |
| C’est quoi la différence Gemini / Gemma ? | Gemini = cloud Google. Gemma = modèle ouvert à lancer chez toi. |
| Pourquoi mon PC chauffe avec Ollama ? | Le CPU/GPU calcule fort. Normal. Regarde aussi si la RAM suffit. |

---

# Si tu manques de temps (coupe dans cet ordre)

1. Raccourcis **Stack locale** (dis juste Ollama + RAM)  
2. Raccourcis **Quelle machine** (dis juste 8 / 16 / 32 Go)  
3. Garde toujours : constat → CPU/GPU/NPU/mémoire → local/cloud → Gemini/Nano/Gemma → Ollama → conclusion
