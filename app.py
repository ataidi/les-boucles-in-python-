# Informations enregistrées
nom_utilisateur = "admin"
mot_de_passe = "python123"

# Compteur de tentatives
tentative = 0

# Autorise au maximum 3 essais
while tentative < 3:

    # Demande les informations de connexion
    utilisateur = input("Nom d'utilisateur : ")
    motdepasse = input("Mot de passe : ")

    # Vérifie si les informations sont correctes
    if utilisateur == nom_utilisateur and motdepasse == mot_de_passe:
        print("Connexion réussie. Bienvenue !")
        break

    # Si les informations sont incorrectes
    else:
        tentative += 1
        print("Nom d'utilisateur ou mot de passe incorrect.")
        print("Il vous reste", 3 - tentative, "tentative(s).")

# Exécuté uniquement après 3 échecs
if tentative == 3:
    print("Compte temporairement bloqué.")
