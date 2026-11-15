# Block A – Importation
from collections import deque

# Block B – Calculer le profit total
def calculer_profit(solution, profits):
    total = 0
    for i in range(len(solution)):
        total += solution[i] * profits[i]
    return total

# Block C – Calculer le poids total
def calculer_poids(solution, poids):
    total = 0
    for i in range(len(solution)):
        total += solution[i] * poids[i]
    return total

# Block D – Générer les voisins
def generer_voisins(solution):
    voisins = []

    for i in range(len(solution)):
        voisin = solution[:]
        voisin[i] = 1 - voisin[i]
        voisins.append(voisin)

    return voisins


# Block E – Initialisation de Tabu Search
def tabu_search(profits, poids, capacite,
                nombre_iterations, taille_tabu):

    nombre_objets = len(profits)

    solution_actuelle = [0] * nombre_objets
    meilleure_solution = solution_actuelle[:]

    meilleur_profit = calculer_profit(
        solution_actuelle, profits
    )

    tabu_list = deque(maxlen=taille_tabu)
    tabu_list.append(solution_actuelle[:])


    # Block F – Boucle principale
    for _ in range(nombre_iterations):

        voisins = generer_voisins(solution_actuelle)


        # Block G – Filtrer les voisins
        voisins = [
            v for v in voisins
            if calculer_poids(v, poids) <= capacite
            and v not in tabu_list
        ]

        if not voisins:
            break


        # Block H – Choisir le meilleur voisin
        solution_actuelle = max(
            voisins,
            key=lambda x: calculer_profit(x, profits)
        )


        # Block I – Mise à jour de la Tabu List
        tabu_list.append(solution_actuelle[:])


        # Block J – Mise à jour de la meilleure solution
        profit_actuel = calculer_profit(
            solution_actuelle, profits
        )

        if profit_actuel > meilleur_profit:
            meilleure_solution = solution_actuelle[:]
            meilleur_profit = profit_actuel

    return meilleure_solution, meilleur_profit


# Block K – Les données du problème
profits = [4, 2, 2, 1, 10]
poids = [12, 2, 1, 1, 4]
capacite = 15

nombre_iterations = 100
taille_tabu = 5


# Block L – Exécuter l'algorithme
meilleure_solution, meilleur_profit = tabu_search(
    profits,
    poids,
    capacite,
    nombre_iterations,
    taille_tabu
)


# Block M – Afficher les résultats
poids_total = calculer_poids(meilleure_solution, poids)

print("Meilleure solution :", meilleure_solution)
print("Profit maximal :", meilleur_profit)
print("Poids total :", poids_total)

for i in range(len(meilleure_solution)):
    if meilleure_solution[i] == 1:
        print("Objet", i + 1)
