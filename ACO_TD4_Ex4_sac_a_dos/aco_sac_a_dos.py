
import random


# Données du problème du sac à dos
valeurs = [4, 2, 1, 10, 2]   # Valeur des objets ($)
poids = [12, 2, 1, 4, 1]    # Poids des objets (kg)
CAPACITE = 15

# Paramètres de l'algorithme ACO
NB_FOURMIS = 10
NB_ITERATIONS = 50
ALPHA = 1.0   # Importance des phéromones
BETA = 2.0    # Importance de l'heuristique
RHO = 0.5     # Taux d'évaporation

n = len(valeurs)

# Initialisation des phéromones et de l'heuristique
pheromones = [1.0] * n
heuristique = [valeurs[i] / poids[i] for i in range(n)]


# Sélection d'un objet par la méthode de la roulette
def selection_roulette(candidats, scores):
    total = sum(scores)

    if total == 0:
        return random.choice(candidats)

    r = random.random()
    cumul = 0

    for c, s in zip(candidats, scores):
        cumul += s / total
        if r <= cumul:
            return c

    return candidats[-1]


# Construction d'une solution par une fourmi
def construire_solution():
    solution = [0] * n
    poids_actuel = 0

    while True:
        # Objets disponibles respectant la capacité
        possibles = [
            i for i in range(n)
            if solution[i] == 0 and poids_actuel + poids[i] <= CAPACITE
        ]

        if not possibles:
            break

        # Calcul des probabilités de sélection
        scores = [
            (pheromones[i] ** ALPHA) * (heuristique[i] ** BETA)
            for i in possibles
        ]

        choix = selection_roulette(possibles, scores)
        solution[choix] = 1
        poids_actuel += poids[choix]

    return solution


# Calcul de la valeur totale d'une solution
def valeur(solution):
    return sum(valeurs[i] for i in range(n) if solution[i])


# Mise à jour des phéromones
def mettre_a_jour_pheromones(solutions):

    # Évaporation des phéromones
    for i in range(n):
        pheromones[i] *= (1 - RHO)

    # Dépôt de phéromones selon la qualité des solutions
    for sol in solutions:
        depot = valeur(sol) / sum(valeurs)

        for i in range(n):
            if sol[i]:
                pheromones[i] += depot


# Algorithme principal ACO
def aco():
    meilleure_sol = None
    meilleure_val = 0

    for _ in range(NB_ITERATIONS):

        # Chaque fourmi construit une solution
        solutions = [
            construire_solution() for _ in range(NB_FOURMIS)
        ]

        mettre_a_jour_pheromones(solutions)

        # Recherche de la meilleure solution
        for sol in solutions:
            val = valeur(sol)

            if val > meilleure_val:
                meilleure_sol = sol.copy()
                meilleure_val = val

    return meilleure_sol, meilleure_val


# Programme principal
if __name__ == "__main__":

    random.seed(42)

    sol, val = aco()

    objets = [i + 1 for i in range(n) if sol[i]]
    poids_total = sum(poids[i] for i in range(n) if sol[i])

    # Affichage des résultats
    print("\n========== RESULTATS ACO ==========")
    print(f"Meilleure solution : {sol}")
    print(f"Objets choisis     : {objets}")
    print(f"Valeur totale      : {val} $")
    print(f"Poids total        : {poids_total} / {CAPACITE} kg")
    print("===================================")
