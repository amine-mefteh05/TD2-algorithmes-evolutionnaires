
# TP 4 – Exercice 3 : Optimisation par essaim de particules (PSO)

## Objectif

Minimiser la fonction de **Rastrigin** à `n` variables avec l'algorithme PSO :

```text
f(x) = somme(xi² - 10*cos(2*pi*xi)) + 10*n
```

Le minimum global est `f(0, ..., 0) = 0`. La fonction possède plusieurs minima locaux, ce qui rend son optimisation difficile.

## Principe de l'algorithme

1. Initialiser aléatoirement les positions et les vitesses des particules.
2. Calculer `pbest` (meilleure position de chaque particule) et `gbest` (meilleure position globale).
3. À chaque itération, pour chaque particule :
   - **Vitesse :** `v = w*v + c1*r1*(pbest - x) + c2*r2*(gbest - x)`
   - **Position :** `x = x + v` (en respectant les bornes).
   - Mettre à jour `pbest` et `gbest` si une meilleure solution est trouvée.
4. Diminuer progressivement le poids d'inertie `w` de 0.9 à 0.4.

## Paramètres utilisés

| Paramètre | Valeur |
|---|---|
| Particules | 50 |
| Itérations | 100 |
| Dimension `n` | 5 |
| Inertie `w` | 0.9 → 0.4 |
| `c1 = c2` | 2.0 |
| Positions | [-5.12 ; 5.12] |
| Vitesses | [-1 ; 1] |

## Exécution

**Prérequis :** Python 3 et NumPy.

```bash
pip install numpy
python ex3_pso.py
```

## Résultat obtenu (seed = 42)

La meilleure valeur trouvée est d'environ **1.99**, contre une valeur initiale d'environ **31.24**. Cela montre que l'essaim améliore progressivement la solution, mais converge ici vers un minimum local au lieu du minimum global (0).

![Résultat de l'exécution du PSO](image.png)

## Fichiers

- `ex3_pso.py` : code source de l'exercice.
- `image.png` : capture du résultat obtenu.
- `README.md` : documentation de l'exercice.
