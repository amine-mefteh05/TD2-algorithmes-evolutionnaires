
# TD4 – Exercice 4 : Problème du sac à dos par colonie de fourmis (ACO)

**Auteur : Amine Mefteh**

## Exemple utilisé (cours – Exemple 1)

Sac de capacité `C = 15 kg`, avec 5 objets :

| Objet | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Valeur (u) | 4 $ | 2 $ | 1 $ | 10 $ | 2 $ |
| Poids (p) | 12 kg | 2 kg | 1 kg | 4 kg | 1 kg |

## Réponses aux questions

### 1. Représentation binaire et nombre de solutions candidates

Une solution est représentée par un vecteur binaire `x = (x1, ..., xn)` :

- `xi = 1` si l'objet i est sélectionné.
- `xi = 0` sinon.

Exemple : `(0, 1, 1, 1, 1)`.

Le nombre total de solutions candidates est `2^n`, soit `2^5 = 32` pour cet exemple. Certaines solutions peuvent dépasser la capacité du sac.

### 2. Formulation mathématique

```text
Maximiser : z = somme(xi * ui)

Sous contraintes :
    somme(xi * pi) <= C
    xi ∈ {0, 1}, pour i = 1..n
```

### 3. Nombre de fourmis et rôle de chaque fourmi

On utilise ici 10 fourmis. Chaque fourmi construit une solution complète en partant d'un sac vide et en ajoutant des objets un par un.

À chaque étape, elle choisit parmi les objets disponibles qui respectent la capacité, avec une probabilité proportionnelle à :

`phéromone^alpha * (ui/pi)^beta`

La construction s'arrête lorsqu'aucun objet supplémentaire ne peut être ajouté.

### 4. Distance entre objets

On peut définir la distance entre deux objets par la différence de leurs rapports valeur/poids :

```text
d(i, j) = | ui/pi - uj/pj |
```

Deux objets proches ont un rapport valeur/poids similaire.

Dans notre implémentation, le rapport `ui/pi` est utilisé directement comme information heuristique. Contrairement au problème du voyageur de commerce, les phéromones sont déposées sur les objets et non sur les arêtes.

### 5. Algorithme

```text
Initialiser les phéromones à 1 pour chaque objet

Répéter NB_ITERATIONS fois :
    Pour chaque fourmi :
        Construire une solution avec la sélection par roulette

    Évaporer les phéromones :
        tau_i = (1 - rho) * tau_i

    Déposer les phéromones selon la qualité des solutions

    Mémoriser la meilleure solution trouvée

Retourner la meilleure solution
```

## Paramètres utilisés

| Paramètre | Valeur |
|---|---|
| Nombre de fourmis | 10 |
| Nombre d'itérations | 50 |
| Alpha (phéromones) | 1.0 |
| Beta (heuristique) | 2.0 |
| Rho (évaporation) | 0.5 |

## Exécution

**Prérequis :** Python 3.

```bash
python aco_sac_a_dos.py
```

## Résultat obtenu

La meilleure solution trouvée sélectionne les objets 2, 3, 4 et 5, pour une valeur totale de **15 $** et un poids de **8 kg**.

![Résultat de l'exécution de l'algorithme ACO](image.png)

Cette solution correspond à l'optimum global du problème. L'objet 1 (12 kg pour 4 $) est écarté, car les autres objets permettent d'obtenir une valeur totale supérieure.

## Fichiers

- `aco_sac_a_dos.py` : code source de l'algorithme.
- `image.png` : capture du résultat obtenu.
- `README.md` : explications et réponses aux questions.
