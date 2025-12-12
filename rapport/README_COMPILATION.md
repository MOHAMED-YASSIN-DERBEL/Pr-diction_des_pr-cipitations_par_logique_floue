# Guide de Compilation du Rapport LaTeX

## Fichiers Créés

- `rapport_rendement_agricole.tex` : Le rapport LaTeX complet (~20 pages)
- `images/` : Dossier pour les captures d'écran

## Prérequis

Pour compiler le rapport LaTeX, vous avez besoin de :

1. **Distribution LaTeX** :
   - Windows : MiKTeX (https://miktex.org/) ou TeX Live
   - Mac : MacTeX
   - Linux : TeX Live (`sudo apt install texlive-full`)

2. **Éditeur LaTeX** (optionnel mais recommandé) :
   - TeXstudio
   - Overleaf (en ligne)
   - VS Code avec l'extension LaTeX Workshop

## Compilation

### Méthode 1 : Ligne de commande

```bash
cd rapport
pdflatex rapport_rendement_agricole.tex
pdflatex rapport_rendement_agricole.tex  # Exécuter 2 fois pour les références
```

### Méthode 2 : Overleaf (en ligne)

1. Allez sur https://www.overleaf.com
2. Créez un nouveau projet
3. Uploadez le fichier `rapport_rendement_agricole.tex`
4. Compilez automatiquement

### Méthode 3 : TeXstudio

1. Ouvrez le fichier .tex avec TeXstudio
2. Appuyez sur F5 ou cliquez sur "Build & View"

## Captures d'écran à Ajouter

Pour compléter le rapport, prenez les captures suivantes de l'application :

1. **screenshot_accueil.png** : Page d'accueil complète
2. **formulaire.png** : Zoom sur le formulaire de saisie
3. **resultats_eleve.png** : Exemple avec rendement élevé
4. **resultats_moyen.png** : Exemple avec rendement moyen
5. **resultats_faible.png** : Exemple avec rendement faible
6. **mobile.png** : Vue responsive sur mobile

### Comment prendre les captures :

1. Lancez l'application : `py app.py`
2. Ouvrez http://127.0.0.1:5000
3. Utilisez l'outil de capture de Windows (Win + Shift + S)
4. Sauvegardez dans le dossier `rapport/images/`

### Insérer les images dans le rapport :

Remplacez les placeholders dans le fichier .tex par :

```latex
\includegraphics[width=0.9\textwidth]{images/screenshot_accueil.png}
```

## Structure du Rapport (20 pages)

1. **Page de garde** (1 page)
2. **Remerciements** (1 page)
3. **Table des matières** (1 page)
4. **Introduction Générale** (2 pages)
5. **Fondements Théoriques** (4 pages)
6. **Conception du Système** (4 pages)
7. **Implémentation Technique** (4 pages)
8. **Interface et Résultats** (3 pages)
9. **Conclusion** (2 pages)
10. **Annexes** (3 pages)
11. **Bibliographie** (1 page)

## Personnalisation

N'oubliez pas de modifier :

1. **Nom de l'université** : Ligne 159
2. **Nom de l'encadrant** : Ligne 173
3. **Année universitaire** : Ligne 193

## Packages LaTeX Requis

Le rapport utilise les packages suivants (installés automatiquement par MiKTeX/TeX Live) :

- babel (français)
- graphicx
- amsmath, amssymb
- listings (code source)
- tikz, pgfplots (graphiques)
- hyperref (liens)
- tcolorbox (boîtes colorées)
- fontawesome5 (icônes)

---

Auteurs : Mohamed Yassine DERBEL & Adem BOUATAY
Date : Décembre 2025
