import time
import random
import msvcrt
from colorama import Fore, init

init(autoreset=True)

# -----------------------------
# Données initiales
# -----------------------------
noms = input("Entrez votre nom : ")
prenoms = input("Entrez votre prénom : ")

donnees_utilisateur = [noms, prenoms]
notes_utilisateur = []

categories = {
    1: {
        "nom": "Fruits",
        "mots": ["Apple", "Orange", "Banana"],
        "indices": [
            "Ma peau est rouge ou verte mais à l'intérieur je suis croquante.",
            "Pleine de vitamine C.",
            "Je suis jaune et courbé."
        ]
    },
    2: {
        "nom": "Couleurs",
        "mots": ["Blue", "Yellow", "Red"],
        "indices": [
            "Je suis toujours dans l'eau.",
            "Je suis toujours dans le matin.",
            "Je suis née à 19h et tout le monde m’aime dans la fraise."
        ]
    },
    3: {
        "nom": "Animes",
        "mots": ["Hunter x Hunter", "One Piece", "Naruto"],
        "indices": [
            "Mon nom contient 3 mots, le premier est le même que le dernier.",
            "J'ai un nombre dans mon nom.",
            "Mon nom est le même que celui de l’anime."
        ]
    },
    4: {
        "nom": "Films",
        "mots": ["Venom", "Extraction", "The Notebook"],
        "indices": [
            "Acteur principal : Tom.",
            "Acteur principal : Chris.",
            "Acteurs principaux : Ryan et Rachel."
        ]
    }
}


# -----------------------------
# Fonctions Utilitaires
# -----------------------------

def saisie_temps_limite(prompt, timeout=10):
    """Lecture d'une lettre avec un délai."""
    print(prompt, end="", flush=True)
    start = time.time()
    typed = ""

    while True:
        if msvcrt.kbhit():
            char = msvcrt.getwch()
            if char == "\r":
                print()
                return typed
            elif char == "\b":
                if len(typed) > 0:
                    typed = typed[:-1]
                    print("\b \b", end="", flush=True)
            else:
                typed += char
                print(char, end="", flush=True)

        if time.time() - start > timeout:
            print("\n" + Fore.YELLOW + "Temps écoulé ! Vous perdez une vie.")
            return None


def lettre_dans_mot(mot, lettre):
    """Vérifie si la lettre est dans le mot."""
    return lettre in mot if lettre else False


def afficher_indice(mot_secret, mots, indices):
    """Affiche l’indice correspondant au mot secret."""
    for i in range(len(mots)):
        if mot_secret == mots[i]:
            print(Fore.CYAN + f"Aide : {indices[i]}")
            break


def demander_aide(mot, categorie, vies):
    """Demande à l'utilisateur s'il veut une aide (coûte 2 vies)."""
    if vies >= 2:
        reponse = input("Souhaitez-vous une aide ? (Y/N) : ")
        if reponse.upper() == "Y":
            afficher_indice(mot, categorie["mots"], categorie["indices"])
            return True, vies - 2
    return False, vies


# -----------------------------
# Fonction principale du jeu
# -----------------------------

def jeu_pendu(categorie):
    mot_secret = random.choice(categorie["mots"])
    mot_recherche = ["_" if c != " " else " " for c in mot_secret]
    vies = 6
    aide_utilisee = False

    while vies > 0 and "_" in mot_recherche:
        if not aide_utilisee:
            aide_utilisee, vies = demander_aide(mot_secret, categorie, vies)

        print(f"\nNombre de vies restantes : {vies}")
        print("Mot à deviner : ", " ".join(mot_recherche))
        lettre = saisie_temps_limite("Entrez une lettre : ", 20)

        if lettre and lettre_dans_mot(mot_secret, lettre):
            for i in range(len(mot_secret)):
                if mot_secret[i] == lettre:
                    mot_recherche[i] = lettre
        else:
            vies -= 1

    return mot_recherche


# -----------------------------
# Lancement du jeu
# -----------------------------

print(f"\nBonjour, {Fore.BLUE}{noms} {prenoms}")

lancer_jeu = input("Souhaitez-vous jouer au jeu du pendu ? (Y/N) : ")

if lancer_jeu.upper() == "Y":
    print("\nChoisissez une catégorie :")
    for key, value in categories.items():
        print(f"{key} - {value['nom']}")

    try:
        choix = int(input("Entrez votre choix (1-4) : "))
        if choix in categories:
            categorie = categories[choix]
            print(Fore.GREEN + f"Vous avez choisi : {categorie['nom']}")
            message = input("Pourquoi avez-vous choisi cette catégorie ? ")
            donnees_utilisateur.append(message)

            confirmation = input("Êtes-vous sûr de vouloir continuer ? (Y/N) : ")
            if confirmation.upper() == "Y":
                print(Fore.RED + "\nRègles du jeu :")
                print("1. Vous avez 6 vies pour deviner le mot.")
                print("2. Vous avez 20 secondes pour entrer une lettre à chaque tour.")
                print("3. La première lettre est en majuscule.")
                print("4. Une aide est possible une fois (coûte 2 vies).\n")
                print("Préparez-vous ! Le jeu commence dans 5 secondes...")
                time.sleep(5)

                resultat = jeu_pendu(categorie)
                print(Fore.LIGHTMAGENTA_EX + "\nRésultat final : ", " ".join(resultat))
            else:
                print("Retour au menu principal.")
        else:
            print("Choix invalide.")
    except ValueError:
        print("Entrée non valide.")

else:
    print("À bientôt !")

# -----------------------------
# Fin - Donnez une note
# -----------------------------

try:
    note = int(input("\nDonnez une note sur 10 pour le jeu : "))
    notes_utilisateur.append(note)
    print("Merci pour votre retour !")
except ValueError:
    print("Note invalide.")
