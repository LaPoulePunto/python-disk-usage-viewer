# Quota - Visualiseur d'espace disque

Application Python pour visualiser l'espace disque utilisé dans un répertoire, avec une interface graphique Tkinter.

## Description

Ce projet comprend deux composants principaux :

- **DirectoryLister** : Classe utilitaire pour parcourir récursivement un répertoire et calculer sa taille totale
- **Quota** : Application graphique qui utilise DirectoryLister pour afficher visuellement l'espace disque utilisé

2. Installez les dépendances avec UV :

```bash
uv sync
```

## Utilisation

### Application graphique

Lancez l'application avec interface graphique :

```bash
uv run python Quota.py
```

Cliquez sur "Run" pour analyser votre répertoire home. L'analyse s'exécute en arrière-plan et affiche les résultats dans l'interface.

### Utilisation en ligne de commande

Vous pouvez également utiliser DirectoryLister directement depuis le terminal :

```bash
uv run python DirectoryLister.py
```

Cela affichera l'arborescence et la taille totale du répertoire home dans le terminal.

```

- Le calcul s'exécute dans un thread séparé pour ne pas bloquer l'interface utilisateur
- Les erreurs de permission sont gérées et affichées dans le terminal
```
