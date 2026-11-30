
import numpy as np


# Fonction objectif : Rastrigin (minimum global = 0)
def objective_function(x):
    n = len(x)
    return np.sum(x**2 - 10 * np.cos(2 * np.pi * x)) + 10 * n


# Algorithme Particle Swarm Optimization (PSO)
def pso(num_particles, num_iterations, w_min, w_max, c1, c2,
        pos_min, pos_max, vel_min, vel_max, n):

    # Initialisation des particules
    pos = np.random.uniform(pos_min, pos_max, (num_particles, n))
    vel = np.random.uniform(vel_min, vel_max, (num_particles, n))

    # Meilleure position de chaque particule (Pbest)
    pbest_pos = pos.copy()
    pbest_val = np.array([objective_function(p) for p in pos])

    # Meilleure position globale (Gbest)
    best = np.argmin(pbest_val)
    gbest_pos = pbest_pos[best].copy()
    gbest_val = pbest_val[best]

    history = [gbest_val]

    # Boucle principale
    for it in range(num_iterations):

        # Diminution progressive du poids d'inertie
        w = w_max - (w_max - w_min) * it / num_iterations

        for i in range(num_particles):

            r1, r2 = np.random.rand(), np.random.rand()

            # Mise à jour de la vitesse
            vel[i] = (w * vel[i]
                      + c1 * r1 * (pbest_pos[i] - pos[i])
                      + c2 * r2 * (gbest_pos - pos[i]))

            vel[i] = np.clip(vel[i], vel_min, vel_max)

            # Mise à jour de la position
            pos[i] = np.clip(pos[i] + vel[i], pos_min, pos_max)

            # Mise à jour de Pbest et Gbest
            val = objective_function(pos[i])

            if val < pbest_val[i]:
                pbest_val[i] = val
                pbest_pos[i] = pos[i].copy()

                if val < gbest_val:
                    gbest_val = val
                    gbest_pos = pos[i].copy()

        history.append(gbest_val)

    return gbest_pos, gbest_val, history


# Programme principal
if __name__ == "__main__":

    np.random.seed(42)

    # Paramètres du PSO
    num_particles = 50
    num_iterations = 100
    w_min, w_max = 0.4, 0.9
    c1, c2 = 2.0, 2.0
    pos_min, pos_max = -5.12, 5.12
    vel_min, vel_max = -1.0, 1.0
    n = 5

    # Exécution de l'algorithme
    best_x, best_f, history = pso(
        num_particles, num_iterations, w_min, w_max,
        c1, c2, pos_min, pos_max, vel_min, vel_max, n
    )

    # Affichage des résultats
    print("\n========== RESULTATS DU PSO ==========")
    print(f"Nombre de particules : {num_particles}")
    print(f"Nombre d'iterations  : {num_iterations}")
    print(f"Meilleure solution   : {np.round(best_x, 6)}")
    print(f"Meilleure valeur     : {best_f:.8f}")

    print("\nEvolution de la meilleure valeur :")
    print(f"Iteration 0   : {history[0]:.6f}")
    print(f"Iteration 50  : {history[50]:.6f}")
    print(f"Iteration 100 : {history[100]:.6f}")

    print("======================================")
