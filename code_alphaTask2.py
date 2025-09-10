import re
import random

# ----- Fonctions de saisie -----
def saisir_nom():
    while True:
        name = input("Entrer votre nom : ").strip()
        if len(name) == 0:
            print("Le nom ne peut pas être vide !")
        elif not name.replace(" ", "").isalpha():
            print("Le nom ne doit contenir que des lettres !")
        else:
            return name

def saisir_password():
    while True:
        password = input("Entrer un mot de passe : ")
        if len(password) < 8:
            print("Mot de passe trop court (au moins 8 caractères).")
        elif not re.search(r"[A-Z]", password):
            print("Il faut au moins une lettre majuscule.")
        elif not re.search(r"[a-z]", password):
            print("Il faut au moins une lettre minuscule.")
        elif not re.search(r"[0-9]", password):
            print("Il faut au moins un chiffre.")
        elif not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            print("Il faut au moins un caractère spécial (!@#$ etc.).")
        else:
            return password

def saisir_argent():
    while True:
        try:
            argent = int(input("Entrer combien d'argent tu as ? "))
            if argent < 0:
                print("L'argent ne peut pas être négatif !")
            else:
                return argent
        except ValueError:
            print("Veuillez entrer un nombre valide !")

# ----- Initialisation -----
print("=== Création de compte ===")
name = saisir_nom()
password = saisir_password()
NomberArgentDansCompte = saisir_argent()

# Dictionnaire des prix des actions
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 120,
    "AMZN": 100
}

# Portefeuille vide
portfolio = []

# ----- Fonctions d’achat et affichage -----
def sauvegarder_portefeuille():
    with open(f"{name}_portfolio.txt", "w") as file:
        file.write("Stock,Quantité,Prix,Investissement\n")
        for stock, qty, price, invest in portfolio:
            file.write(f"{stock},{qty},{price},{invest}\n")
        total_investment = sum([invest for _, _, _, invest in portfolio])
        file.write(f"Investissement total:,{total_investment}\n")
        file.write(f"Argent restant:,{NomberArgentDansCompte}\n")
    print(f"Portefeuille sauvegardé dans '{name}_portfolio.txt'")

def acheter_actions():
    global NomberArgentDansCompte
    n = int(input("Combien d'actions voulez-vous acheter ? "))
    for i in range(n):
        stock_name = input(f"Nom de l'action #{i+1} : ").upper()
        try:
            quantity = int(input(f"Quantité pour {stock_name} : "))
        except ValueError:
            print("Veuillez entrer un nombre valide pour la quantité !")
            continue

        if stock_name not in stock_prices:
            print(f"Action {stock_name} non trouvée dans la liste des prix !")
            continue
        if quantity <= 0:
            print("La quantité doit être positive !")
            continue

        price = stock_prices[stock_name]
        total_cost = price * quantity

        if total_cost > NomberArgentDansCompte:
            print(f"Vous n'avez pas assez d'argent pour acheter {quantity} actions de {stock_name}.")
        else:
            NomberArgentDansCompte -= total_cost
            portfolio.append((stock_name, quantity, price, total_cost))
            print(f"Achat réussi ! Argent restant : {NomberArgentDansCompte} MAD")
            sauvegarder_portefeuille()  # Sauvegarde automatique

def afficher_portefeuille():
    if not portfolio:
        print("Votre portefeuille est vide.")
        return
    total_investment = sum([invest for _, _, _, invest in portfolio])
    print("\n=== Portefeuille ===")
    for stock, qty, price, invest in portfolio:
        print(f"{stock} : {qty} actions x ${price} = ${invest}")
    print(f"Investissement total : ${total_investment}")
    print(f"Argent restant : {NomberArgentDansCompte} MAD")

def simuler_gain_perte():
    if not portfolio:
        print("Pas d'actions à simuler.")
        return
    print("\n=== Simulation gain/perte ===")
    for i in range(len(portfolio)):
        stock, qty, old_price, invest = portfolio[i]
        new_price = old_price + random.randint(-20, 50)  # variation aléatoire
        gain = (new_price - old_price) * qty
        print(f"{stock} : ancien prix ${old_price}, nouveau prix ${new_price}, gain/perte ${gain}")

# ----- Menu interactif -----
while True:
    print("\n=== Menu ===")
    print("1. Acheter des actions")
    print("2. Voir portefeuille")
    print("3. Simuler gain/perte")
    print("4. Quitter")
    choix = input("Choisissez une option : ")

    if choix == "1":
        acheter_actions()
    elif choix == "2":
        afficher_portefeuille()
    elif choix == "3":
        simuler_gain_perte()
    elif choix == "4":
        print("Merci d'avoir utilisé le simulateur !")
        sauvegarder_portefeuille()
        break
    else:
        print("Option invalide !")
