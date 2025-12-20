# AdventOfCode-2025

## Bench des solutions

Un petit script `bench.py` permet de mesurer les temps de `parse`, `part1` et `part2` pour un jour donné.

Exemples :

- `python3 bench.py day02` — benchmarke tous les fichiers `.py` dans `day02` sur `day02/input.txt`.
- `python3 bench.py 2 --targets day02.py day02-optimized.py --runs 10 --warmup 2` — cible explicitement des fichiers et ajuste le nombre de répétitions.
- `python3 bench.py day01 --no-copy-data` — évite les copies profondes entre `part1` et `part2` si les fonctions ne mutent pas les données.

Le script saute automatiquement les implémentations qui ne se chargent pas (dépendance manquante, etc.) en affichant l'erreur correspondante.
