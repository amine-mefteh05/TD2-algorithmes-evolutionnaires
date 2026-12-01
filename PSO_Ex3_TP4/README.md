# TP 4 – Exercice 3 : Optimisation par essaim de particules (PSO)

## Objectif

Maximiser la fonction **f(x)** à `n` variables avec l'algorithme PSO :

```text
f(x) = somme(-xi² + 4*xi)
```

Le maximum global est atteint en `x = (2, ..., 2)`, avec `f(2, ..., 2) = 4*n`. La fonction est concave et possède un unique maximum global.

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
python PSO_TD4_ex3.py
```

## Résultat obtenu (seed = 42)

La meilleure solution trouvée est approximativement :

`[2.000000, 2.000003, 2.000000, 2.000003, 2.000006]`

La meilleure valeur obtenue est proche de **20**, qui correspond au maximum global théorique pour `n = 5`.

Cela montre que l'essaim converge vers la solution optimale de la fonction.

![Résultat de l'exécution du PSO](image.png)

## Fichiers

- `PSO_TD4_ex3.py` : code source de l'exercice.
- `image.png` : capture du résultat obtenu.
- `README.md` : documentation de l'exercice.