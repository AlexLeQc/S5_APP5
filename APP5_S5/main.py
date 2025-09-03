import statistics as stats
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import chi2, norm

# Charger les données
with open('assets/TempsDeJeu.txt', 'r') as file:
    data = [float(line.strip()) for line in file]

# Calcul des statistiques descriptives
moyenne = stats.mean(data)
mediane = stats.median(data)
try:
    mode = stats.mode(data)
except stats.StatisticsError:
    mode = "Aucun mode unique"  # Gérer les cas sans mode unique
ecart_type = stats.stdev(data)  # Écart type sans biais
variance = stats.variance(data)  # Variance sans biais
minimum = min(data)
maximum = max(data)
etendue = maximum - minimum

# Affichage des résultats dans un tableau
tableau_stats = {
    "Moyenne": moyenne,
    "Médiane": mediane,
    "Mode": mode,
    "Écart type": ecart_type,
    "Variance": variance,
    "Minimum": minimum,
    "Maximum": maximum,
    "Étendue": etendue
}

# Affichage du tableau des statistiques
for k, v in tableau_stats.items():
    print(f"{k}: {v}")

print('\n')
print('#############################################################')
# Déterminer le nombre de classes avec la règle de la racine carrée
n = len(data)
k = int(np.sqrt(n))  # Calcul de la racine carrée

# Calculer l'étendue et la largeur des classes
data_min, data_max = min(data), max(data)
etendue = data_max - data_min
largeur_classe = round(etendue / k, 2)  # Largeur de classe arrondie à 2 chiffres

# Initialiser les tableaux
limites = []
centres = []
frequences = []
frequences_relatives = []
frequences_cumulees = []

# Remplir le tableau des classes et des fréquences
borne_inf = data_min
frequence_cumulee = 0
for i in range(k):
    # Définir les limites de la classe
    borne_sup = borne_inf + largeur_classe + 0.1
    limites.append((round(borne_inf, 3), round(borne_sup, 3)))  # Limites arrondies à 2 chiffres

    # Calculer le centre de la classe
    centre = (borne_inf + borne_sup) / 2
    centres.append(round(centre, 3))  # Centre arrondi à 2 chiffres

    # Compter les valeurs dans cette classe
    frequence = sum(borne_inf <= x < borne_sup for x in data)
    frequences.append(frequence)

    # Calculer la fréquence relative
    frequence_relative = round(frequence / n, 3)  # Fréquence relative arrondie à 2 chiffres
    frequences_relatives.append(frequence_relative)

    # Calculer la fréquence cumulée
    frequence_cumulee += frequence_relative
    frequences_cumulees.append(frequence_cumulee)

    # Passer à la classe suivante
    borne_inf = borne_sup

# Afficher le tableau des fréquences avec deux chiffres après la virgule
print("Classes\t\tLimites\t\t\tCentres\t\tFréquences\tFréquences relatives\tFréquences cumulées")
for i in range(k):
    print(f"{i + 1}\t\t{limites[i]}\t\t{centres[i]:.2f}\t\t{frequences[i]}\t\t{frequences_relatives[i]:.2f}\t\t\t{frequences_cumulees[i]}")

# Tracer l'histogramme avec les classes définies
plt.hist(data, bins=[lim[0] for lim in limites] + [limites[-1][1]], edgecolor='black')
plt.xlabel("Temps de jeu (minutes)")
plt.ylabel("Nombre de joueurs")
plt.title("Distribution du temps de jeu des joueurs")
plt.show()

# Valeur critique z pour un intervalle de confiance de 95%
z_alpha_2 = 1.96  # Pour un niveau de confiance de 95%

# Calcul de l'erreur type
erreur_type = ecart_type / np.sqrt(n)

# Calcul de l'intervalle de confiance
intervalle_confiance = z_alpha_2 * erreur_type

# Calcul de l'intervalle de confiance complet
ic_inf = moyenne - intervalle_confiance
ic_sup = moyenne + intervalle_confiance

# Affichage de l'intervalle de confiance
print('\n')
print(f"L'intervalle de confiance à 95% pour la moyenne des temps de jeu est :")
print(f"[{ic_inf:.2f}, {ic_sup:.2f}[")
print('\n')

# Hypothèse nulle : la moyenne des temps de jeu est égale à 300 minutes
mu_0 = 300  # Moyenne hypothétique

# Calcul de la statistique de test z
z_calculé = (moyenne - mu_0) / (ecart_type / np.sqrt(n))

# Affichage de la statistique de test
print(f"Valeur de la statistique de test z : {z_calculé:.2f}")

# Comparaison avec la valeur critique z
if abs(z_calculé) > z_alpha_2:
    print("L'hypothèse nulle est rejetée. Les données fournissent suffisamment de preuves pour dire que la moyenne des temps de jeu est différente de 300 minutes.")
else:
    print("L'hypothèse nulle ne peut pas être rejetée. Les données ne fournissent pas suffisamment de preuves pour dire que la moyenne des temps de jeu est différente de 300 minutes.")

print('\n')

z_alpha = -1.645
X = z_alpha * (ecart_type/np.sqrt(n)) + mu_0

Z_X = (X - moyenne) / (ecart_type/np.sqrt(n))

probability_Z_X = 0.986447

erreur_type_2 = 1 - probability_Z_X

print("L'erreur de deuxième espèce :", erreur_type_2)
print("\n")

# Paramètres du test de la variance
sigma_0 = 50  # Écart-type hypothétique sous H0
sigma_0_carre = sigma_0**2  # Variance hypothétique sous H0
n = len(data)  # Taille de l'échantillon
s2 = variance  # Variance de l'échantillon

# Calcul de la statistique de test chi-deux
chi2_calculé = (n - 1) * s2 / sigma_0_carre
ddl = n - 1  # Degrés de liberté

# Valeurs critiques pour un test bilatéral à alpha = 0.05
alpha = 0.05
chi2_critique_inf = chi2.ppf(alpha / 2, ddl)
chi2_critique_sup = chi2.ppf(1 - alpha / 2, ddl)

# Affichage des résultats
print(f"Statistique de test chi2 calculée : {chi2_calculé:.2f}")
print(f"Intervalle de rejet : [{chi2_critique_inf:.2f}, {chi2_critique_sup:.2f}]")

# Décision du test
if chi2_calculé < chi2_critique_inf or chi2_calculé > chi2_critique_sup:
    print("L'hypothèse nulle est rejetée. La variance des temps de jeu est différente de 2500.")
else:
    print("L'hypothèse nulle ne peut pas être rejetée. Les données ne fournissent pas suffisamment de preuves pour dire que la variance des temps de jeu est différente de 2500.")
print("\n")


# Test de normalité - Test de Khi-deux
# On va comparer les fréquences observées et attendues dans chaque classe
# On suppose que les données suivent une loi normale avec la même moyenne et écart-type que l'échantillon
print("Classe\tBg\t\t\tBd\t\t\t\tPi")
# Calcul des fréquences attendues sous l'hypothèse de normalité
frequences_attendues = []
for i in range(k):
    # Calcul de la probabilité que les valeurs tombent dans chaque classe (sous l'hypothèse d'une loi normale)
    p_inf = norm.cdf(limites[i][0], loc=moyenne, scale=ecart_type)
    p_sup = norm.cdf(limites[i][1], loc=moyenne, scale=ecart_type)
    borne_g = (limites[i][0]-moyenne)/ecart_type
    borne_d = (limites[i][1]-moyenne)/ecart_type
    prob = p_sup - p_inf
    frequences_attendues.append(prob * n)
    print(f"{i+1}\t\t{borne_g:.3f}\t\t{borne_d:.3f}\t\t{prob:.5f}")

# Test de Khi-deux
chi2_calcule = sum(((f - f_att)**2) / f_att for f, f_att in zip(frequences, frequences_attendues))
ddl = k - 2 - 1  # Degrés de liberté (nombre de classes - 1 - 1 pour la moyenne estimée)

# Valeur critique du test Khi-deux pour un alpha = 0.05
alpha = 0.05
chi2_critique = chi2.ppf(1 - alpha, ddl)


# Création du tableau pour le test de Khi-deux
print("\nTableau pour le test de Khi-deux :\n")
print("Classe\t\tLimites\t\t\tO_i\t\tE_i\t\tO_i - E_i\t(O_i - E_i)^2 / E_i")

contributions_chi2 = []
for i in range(k):
    O_i = frequences[i]
    E_i = frequences_attendues[i]
    diff = O_i - E_i
    contribution = (diff**2) / E_i if E_i != 0 else 0  # Éviter la division par zéro
    contributions_chi2.append(contribution)
    print(f"{i+1}\t\t{limites[i]}\t{O_i:.2f}\t\t{E_i:.3f}\t\t{diff:.3f}\t\t{contribution:.3f}")

# Afficher la somme des contributions
somme_chi2 = sum(contributions_chi2)
print("\nSomme des contributions au Khi-deux : {:.4f}".format(somme_chi2))

# Décision du test basée sur la somme
print(f"\nValeur critique pour le Khi-deux (ddl={ddl}, alpha=0.05) : {chi2_critique:.2f}")
if somme_chi2 > chi2_critique:
    print("L'hypothèse nulle est rejetée. Les données ne suivent pas une distribution normale.")
else:
    print("L'hypothèse nulle ne peut pas être rejetée. Les données suivent une distribution normale.")

# Paramètres de la simulation
lambdas = [10, 50, 100]  # Taux d'arrivée des joueurs en joueurs par minute
n_simulations = 10000  # Nombre d'échantillons



#Mandat num3

def inverse_cdf(u):
    # Appliquer l'inversion en fonction de la valeur de u et l'approximation pour x >= 0
    x_positive = np.sqrt(-8 * np.log(1 - (2 * u - 1)**2) / np.pi)
    return np.where(u >= 0.5, x_positive, -x_positive)

# Paramètres de simulation
lambda_values = [10, 50, 100]  # Taux moyen d'arrivées (joueurs/minute)
mu = moyenne  # Moyenne du temps de jeu (minutes)
sigma = ecart_type  # Écart-type du temps de jeu (minutes)
num_samples = 10000  # Nombre d'échantillons Monte Carlo

# Génération des échantillons P (temps entre arrivées)
U = np.random.uniform(0, 1, num_samples)

# Génération des échantillons Q (durées de jeu)
Q_standart_normal = inverse_cdf(U)

Q_normal = moyenne + ecart_type * Q_standart_normal
# Simulation et analyses
for lam in lambda_values:

    P = -np.log(U) / lam  # Méthode de transformation inverse

    # Vérification des distributions
    plt.figure(figsize=(10, 4))
    plt.subplot(1, 2, 1)
    plt.hist(P, bins=50, density=True, alpha=0.7, label=f"λ = {lam}")
    plt.title("Distribution de P (Exponentielle)")
    plt.xlabel("Temps entre arrivées (minutes)")
    plt.ylabel("Densité")

    plt.subplot(1, 2, 2)
    plt.hist(Q_normal, bins=50, density=True, alpha=0.7, color='orange')
    plt.title("Distribution de Q (Normale)")
    plt.xlabel("Durée de jeu (minutes)")
    plt.ylabel("Densité")
    plt.show()

    # Calcul des instants de branchement
    instants_br = np.cumsum(P)

    # Simulation de joueurs actifs à chaque minute
    max_time = int(np.max(instants_br + Q_normal))  # Durée totale simulée
    joueurs_actifs = np.zeros(max_time)

    for t in range(max_time):
        joueurs_actifs[t] = np.sum((instants_br <= t) & (instants_br + Q_normal > t))

    # Calcul du nombre moyen de joueurs actifs
    mean_players = np.mean(joueurs_actifs)
    print(f"λ = {lam} : Nombre moyen de joueurs actifs = {mean_players:.2f}")

    # Tracer les joueurs actifs
    plt.figure(figsize=(8, 4))
    plt.plot(joueurs_actifs, label=f"λ = {lam}")
    plt.title(f"Nombre de joueurs actifs (λ = {lam})")
    plt.xlabel("Temps (minutes)")
    plt.ylabel("Joueurs actifs")
    plt.legend()
    plt.show()
