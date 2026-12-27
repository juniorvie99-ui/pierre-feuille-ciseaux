print("=== PIERRE FEUILLE CISEAUX ===")
prenom = input("Ton prenom ? ")
print("Salut", prenom, "on commence !")

score_joueur = 0
score_ordi = 0
choix = ["pierre", "feuille", "ciseaux"]
import random

def play():
    global score_joueur, score_ordi
    joueur = input("pierre, feuille ou ciseaux ? ").lower()
    if joueur not in choix:
        print("Choix invalide !")
        return
    ordi = random.choice(choix)
    print("Ordi :", ordi)
    if joueur == ordi:
        print("Egalite !")
    elif (joueur == "pierre" and ordi == "ciseaux") or (joueur == "feuille" and ordi == "pierre") or (joueur == "ciseaux" and ordi == "feuille"):
        print("Tu gagnes !")
        score_joueur += 1
    else:
        print("Ordi gagne !")
        score_ordi += 1
    print("Score - Toi :", score_joueur, "| Ordi :", score_ordi)

def Reset():
    global score_joueur, score_ordi
    score_joueur = 0
    score_ordi = 0
    print("Scores remis a zero !")

def Exit():
    print("Score final - Toi :", score_joueur, "| Ordi :", score_ordi)
    print("Merci d'avoir joue, a bientot !")

while True:
    menu = input("\n1. Jouer  2. Reset  3. Exit : ")
    if menu == "1":
        play()
    elif menu == "2":
        Reset()
    elif menu == "3":
        Exit()
        break
    else:
        print("Choisis 1, 2 ou 3")