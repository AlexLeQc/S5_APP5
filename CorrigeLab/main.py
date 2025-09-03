import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import root_scalar

def numero1(N):
    valeurs = np.random.rand(N) * 10 - 5
    moyenne = np.mean(valeurs)
    ecart_type = np.std(valeurs)

    moyenne_theorique = 0
    ecart_theorique = np.sqrt((5 - (-5))**2 / 12)

    erreur_moyenne = np.sqrt((moyenne - moyenne_theorique) ** 2)
    erreur_ecart = np.sqrt((ecart_type - ecart_theorique) ** 2)

    plt.hist(valeurs, bins=30, alpha=0.7, edgecolor='black')
    plt.title(f'Histogramme de N = {N}')
    plt.xlabel('Valeurs')
    plt.ylabel('Fréquence')
    plt.show()

    print(f'N = {N}')
    print(f"Moyenne échantillon: {moyenne:.4f}")
    print(f"Ecart-type échantillon: {ecart_type:.4f}")
    print(f"Erreur quadratique de la moyenne: {erreur_moyenne:.4f}")
    print(f"Erreur quadratique de l'écart-type: {erreur_ecart:.4f}")
    print('-' * 40)

def numero2(N):
    sigma = 2
    mu = 10
    valeurs = sigma * np.random.randn(N) + mu
    moyenne = np.mean(valeurs)
    ecart_type = np.std(valeurs)

    erreur_moyenne = np.sqrt((moyenne - mu) ** 2)
    erreur_ecart = np.sqrt((ecart_type - sigma) ** 2)

    plt.hist(valeurs, bins=30, alpha=0.7, edgecolor='black')
    plt.title(f'Histogramme de N = {N}')
    plt.xlabel('Valeurs')
    plt.ylabel('Fréquence')
    plt.show()

    print(f'N = {N}')
    print(f"Moyenne échantillon: {moyenne:.4f}")
    print(f"Ecart-type échantillon: {ecart_type:.4f}")
    print(f"Erreur quadratique de la moyenne: {erreur_moyenne:.4f}")
    print(f"Erreur quadratique de l'écart-type: {erreur_ecart:.4f}")
    print('-' * 40)

def numero3(N, fct):
    u1 = np.random.rand(N)
    u2 = np.random.rand(N)
    if fct == "cos":
        valeurs = 10 + 2 * np.cos(2 * np.pi * u1) * np.sqrt(-2 * np.log(u2))
    else:
        valeurs = 10 + 2 * np.sin(2 * np.pi * u1) * np.sqrt(-2 * np.log(u2))

    moyenne = np.mean(valeurs)
    ecart_type = np.std(valeurs)

    erreur_moyenne = np.sqrt((moyenne - 10) ** 2)
    erreur_ecart = np.sqrt((ecart_type - 2) ** 2)

    plt.hist(valeurs, bins=30, alpha=0.7, edgecolor='black')
    plt.title(f'Histogramme de N = {N} en utilisant la fct avec {"cos" if fct == "cos" else "sin"}')
    plt.xlabel('Valeurs')
    plt.ylabel('Fréquence')
    plt.show()

    print(f'N = {N}')
    print(f"Moyenne échantillon: {moyenne:.4f}")
    print(f"Ecart-type échantillon: {ecart_type:.4f}")
    print(f"Erreur quadratique de la moyenne: {erreur_moyenne:.4f}")
    print(f"Erreur quadratique de l'écart-type: {erreur_ecart:.4f}")
    print('-' * 40)

def F(x):
    if x >= 0:
        return 0.5 * (1 + np.sqrt(1 - np.exp(-1*x**2 * np.sqrt(np.pi/8))))
    else:
        return 1 - F(abs(x))


def inverse_F(u):
    # Fonction racine pour root_scalar
    def func(x):
        return F(x) - u

    # Résolution numérique de la fonction racine
    if u < 0.5:
        sol = root_scalar(func, bracket=[-10, 0], method='bisect')
    else:
        sol = root_scalar(func, bracket=[0, 10], method='bisect')

    return sol.root

def numero4(N):
    x_values = np.linspace(-5, 5, 1000)  # Intervalle de x de -5 à 5
    cdf_values = np.array([F(x) for x in x_values])  # Calcul de F(x) pour chaque valeur de x

    # Tracé de la CDF
    plt.plot(x_values, cdf_values, label='CDF approximative')
    plt.title("Fonction de Distribution Cumulative (CDF) Approximative")
    plt.xlabel("x")
    plt.ylabel("F(x)")
    plt.grid(True)
    plt.legend()
    plt.show()

    U = np.random.rand(N)

    # Génération des valeurs normalement distribuées via l'inverse de la CDF
    X_standard_normal = np.array([inverse_F(u) for u in U])

    # Ajustement pour obtenir une distribution normale N(10, 2)
    X_normal = 10 + 2 * X_standard_normal

    # Tracé de l'histogramme des valeurs obtenues
    plt.hist(X_normal, bins=30, alpha=0.7, edgecolor='black')
    plt.title(f'Histogramme des valeurs générées pour N = {N}')
    plt.xlabel('Valeurs')
    plt.ylabel('Fréquence')
    plt.grid(True)
    plt.show()

    # Calcul de la moyenne et de l'écart-type pour vérifier la distribution
    mean_sample = np.mean(X_normal)
    std_sample = np.std(X_normal)
    print(f"Moyenne échantillon: {mean_sample}")
    print(f"Ecart-type échantillon: {std_sample}")

def numero5(N):
    # Pour trouver l'aire d'un cercle
    x = np.random.rand(N)
    y = np.random.rand(N)
    n1 = 0

    for i in range(N):
        if np.sqrt(x[i]**2 + y[i]**2) <= 1:
            n1 += 1

    print(f"Aire du cercle: {n1*4/N}")

    z = np.random.rand(N)
    n2 = 0

    for i in range(N):
        if np.sqrt(x[i]**2 + y[i]**2 + z[i]**2) <= 1:
            n2 += 1

    print(f"Aire d'une sphère: {8*n2/N}")

if __name__ == '__main__':
    numero5(100_000)
