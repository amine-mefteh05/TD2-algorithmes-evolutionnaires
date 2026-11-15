# ==========================================
# Algorithme génétique – Problème du sac à dos
# ==========================================

# Bloc 1 – Initialisation et paramètres
import random

# Données du problème
profits = [4, 2, 2, 1, 10]
poids = [12, 2, 1, 1, 4]
capacite = 15

# Paramètres de l'algorithme génétique
n = len(profits)
taille_pop = 30
nb_generations = 100
pc = 0.8             # Probabilité de croisement
pm = 0.1             # Probabilité de mutation
taille_tournoi = 3


# Bloc 2 – Génération de la population initiale
def generer_individu():
    return [random.randint(0, 1) for _ in range(n)]


def generer_population():
    population = []

    for i in range(taille_pop):
        individu = generer_individu()
        population.append(individu)

    return population


# Bloc 3 – Fonction Fitness
def fitness(individu):
    poids_total = sum(
        individu[i] * poids[i] for i in range(n)
    )

    profit_total = sum(
        individu[i] * profits[i] for i in range(n)
    )

    if poids_total > capacite:
        return -1

    return profit_total


# Bloc 4 – Sélection des parents
def selection(population):
    candidats = random.sample(population, taille_tournoi)
    meilleur = max(candidats, key=fitness)

    return meilleur


# Bloc 5 – Croisement (Crossover)
def croisement(parent1, parent2):
    if random.random() < pc:
        point = random.randint(1, n - 1)

        enfant1 = parent1[:point] + parent2[point:]
        enfant2 = parent2[:point] + parent1[point:]

    else:
        enfant1 = parent1[:]
        enfant2 = parent2[:]

    return enfant1, enfant2


# Bloc 6 – Mutation
def mutation(individu):
    for i in range(n):
        if random.random() < pm:
            individu[i] = 1 - individu[i]

    return individu


# Bloc 7 – Réparation des solutions
def reparer(individu):
    while sum(individu[i] * poids[i] for i in range(n)) > capacite:

        objets_selectionnes = [
            i for i in range(n) if individu[i] == 1
        ]

        i = random.choice(objets_selectionnes)
        individu[i] = 0

    return individu


# Bloc 8 – Affichage et test de la réparation

individu = [1, 1, 1, 1, 1]

print("Avant réparation :")
print("Individu :", individu)

poids_initial = sum(individu[i] * poids[i] for i in range(n))
print("Poids total :", poids_initial)

individu = reparer(individu)

poids_final = sum(individu[i] * poids[i] for i in range(n))
profit_final = sum(individu[i] * profits[i] for i in range(n))

print("\nAprès réparation :")
print("Individu :", individu)
print("Poids total :", poids_final)
print("Profit total :", profit_final)
