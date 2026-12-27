import random
from tkinter import *

root = Tk()
root.title("Pierre Feuille Ciseaux")
root.geometry("400x350")

choix = ["pierre", "feuille", "ciseaux"]
score_joueur = 0
score_ordi = 0

Result = StringVar()
choix_joueur = StringVar()

def play():
    global score_joueur, score_ordi
    joueur = choix_joueur.get().lower()
    if joueur not in choix:
        Result.set("Ecris pierre, feuille ou ciseaux !")
        return
    ordi = random.choice(choix)
    if joueur == ordi:
        resultat = "Egalite !"
    elif (joueur == "pierre" and ordi == "ciseaux") or (joueur == "feuille" and ordi == "pierre") or (joueur == "ciseaux" and ordi == "feuille"):
        resultat = "Tu gagnes !"
        score_joueur += 1
    else:
        resultat = "Ordi gagne !"
        score_ordi += 1
    Result.set("Toi: " + joueur + " | Ordi: " + ordi + " -> " + resultat + " | Score " + str(score_joueur) + "-" + str(score_ordi))

def Reset():
    global score_joueur, score_ordi
    score_joueur = 0
    score_ordi = 0
    choix_joueur.set("")
    Result.set("Scores remis a zero !")

def Exit():
    root.destroy()

Label(root, text="Pierre Feuille Ciseaux", font=("Arial", 16, "bold")).pack(pady=10)
Label(root, text="Ton choix (pierre, feuille ou ciseaux) :").pack()
Entry(root, textvariable=choix_joueur, width=30).pack(pady=5)

Entry(root, textvariable=Result, width=55).pack(pady=10)

Button(root, text="PLAY", command=play, width=15).pack(pady=5)
Button(root, text="RESET", command=Reset, width=15).pack(pady=5)
Button(root, text="EXIT", command=Exit, width=15).pack(pady=5)

root.mainloop()