import random
import math


def monte_carlo_circle(n_points):
    # Nombre de points à l'intérieur du cercle
    n_inside = 0

    for _ in range(n_points):
        x = random.random()  # Génère un nombre aléatoire pour x entre [0, 1]
        y = random.random()  # Génère un nombre aléatoire pour y entre [0, 1]

        # Vérifie si le point est à l'intérieur du cercle
        if x ** 2 + y ** 2 <= 1:
            n_inside += 1

    # Calcul de l'aire estimée du cercle (multiplication par 4 pour un quart de cercle)
    area = 4 * n_inside / n_points
    return area


def monte_carlo_sphere(n_points):
    # Nombre de points à l'intérieur de la sphère
    n_inside = 0

    for _ in range(n_points):
        x = random.random()  # Génère un nombre aléatoire pour x entre [0, 1]
        y = random.random()  # Génère un nombre aléatoire pour y entre [0, 1]
        z = random.random()  # Génère un nombre aléatoire pour z entre [0, 1]

        # Vérifie si le point est à l'intérieur de la sphère
        if x ** 2 + y ** 2 + z ** 2 <= 1:
            n_inside += 1

    # Calcul du volume estimé de la sphère (multiplication par 8 pour un octant du cube)
    volume = 8 * n_inside / n_points
    return volume


# Nombre de points pour la simulation
n_points = 100000

# Estimation de l'aire du cercle
area_estimate = monte_carlo_circle(n_points)
print(f"Aire estimée du cercle : {area_estimate}")

volume_2d_estimate = 4*area_estimate/3
print(f"Volume estimé 2d : {volume_2d_estimate}")

# Estimation du volume de la sphère
volume_estimate = monte_carlo_sphere(n_points)
print(f"Volume estimé de la sphère en 3d : {volume_estimate}")

# Comparaison avec les valeurs théoriques
print(f"Aire théorique du cercle : {math.pi}")
print(f"Volume théorique de la sphère : {4 * math.pi / 3}")
