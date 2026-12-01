
import random

DISTANCES_TSP = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5, 5, 2, 10, 2, 9],
    [2, 0, 10, 4, 14, 3, 7, 15, 8, 2, 2, 9, 10, 3, 4],
    [2, 10, 0, 1, 4, 3, 4, 3, 2, 3, 2, 1, 7, 4, 1],
    [7, 4, 1, 0, 2, 15, 7, 7, 5, 4, 2, 4, 7, 1, 3],
    [15, 14, 4, 2, 0, 7, 3, 2, 2, 7, 8, 6, 8, 2, 5],
    [2, 3, 3, 15, 7, 0, 1, 7, 2, 10, 3, 5, 7, 3, 1],
    [5, 7, 4, 7, 3, 1, 0, 2, 1, 3, 6, 2, 4, 10, 7],
    [7, 15, 3, 7, 2, 7, 2, 0, 1, 4, 2, 9, 4, 7, 7],
    [6, 8, 2, 5, 2, 2, 1, 1, 0, 2, 3, 5, 7, 1, 5],
    [5, 2, 3, 4, 7, 10, 3, 4, 2, 0, 8, 10, 15, 7, 1],
    [5, 2, 2, 2, 8, 3, 6, 2, 3, 8, 0, 7, 8, 5, 6],
    [2, 9, 1, 4, 6, 5, 2, 9, 5, 10, 7, 0, 6, 10, 6],
    [10, 10, 7, 7, 8, 7, 4, 4, 7, 15, 8, 6, 0, 1, 9],
    [2, 3, 4, 1, 2, 3, 10, 7, 1, 7, 5, 10, 1, 0, 4],
    [9, 4, 1, 3, 5, 1, 7, 7, 5, 1, 6, 6, 9, 4, 0]
]

N_VILLES = len(DISTANCES_TSP)


def calculer_distance(solution):

    distance = 0

    for i in range(len(solution)):
        distance += DISTANCES_TSP[
            solution[i]
        ][
            solution[(i + 1) % len(solution)]
        ]

    return distance


def construire_solution(pheromones, alpha=1, beta=3):

    depart = random.randint(0, N_VILLES - 1)

    solution = [depart]
    non_visitees = set(range(N_VILLES))
    non_visitees.remove(depart)

    while non_visitees:

        ville_actuelle = solution[-1]

        villes = list(non_visitees)
        probabilites = []

        for ville in villes:

            tau = pheromones[ville_actuelle][ville] ** alpha

            eta = (
                1 / DISTANCES_TSP[ville_actuelle][ville]
            ) ** beta

            probabilites.append(tau * eta)

        prochaine_ville = random.choices(
            villes,
            weights=probabilites,
            k=1
        )[0]

        solution.append(prochaine_ville)
        non_visitees.remove(prochaine_ville)

    return solution


def ACO(iterations=500, nombre_fourmis=30,
        evaporation=0.3, alpha=1, beta=3, Q=100):

    pheromones = [
        [1.0] * N_VILLES
        for _ in range(N_VILLES)
    ]

    meilleure_solution = None
    meilleure_distance = float('inf')

    for iteration in range(iterations):

        solutions = []

        for _ in range(nombre_fourmis):

            solution = construire_solution(
                pheromones, alpha, beta
            )

            distance = calculer_distance(solution)

            solutions.append((solution, distance))

            if distance < meilleure_distance:

                meilleure_solution = solution[:]
                meilleure_distance = distance

        # Evaporation
        for i in range(N_VILLES):
            for j in range(N_VILLES):
                pheromones[i][j] *= (1 - evaporation)

        # Depot des pheromones
        for solution, distance in solutions:

            depot = Q / distance

            for i in range(N_VILLES):

                ville1 = solution[i]
                ville2 = solution[(i + 1) % N_VILLES]

                pheromones[ville1][ville2] += depot
                pheromones[ville2][ville1] += depot

    return meilleure_solution, meilleure_distance


if __name__ == "__main__":

    print("=== TSP - ACO ===")

    sol, dist = ACO()

    print("Meilleure solution :", sol)
    print("Distance minimale :", dist)
    print("Circuit :", sol + [sol[0]])
