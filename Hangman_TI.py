import random

mots = ["alpha", "internship", "programmation", "hangman", "automatisation"]
mystere = random.choice(mots)
tiret = ["_"] * len(mystere)
tentative = 6
dejaEssaye = [ ]

print("-------- BASIC HANGMAN GAME --------")
rep = input("Es tu prêt à commencer le jeu ? (yes / no) ").lower()

while(tentative and rep == "yes"):
    print(" ".join(tiret))
    print("Tentatives restantes :", tentative)
    print("Lettres déjà essayées :", ", ".join(dejaEssaye))
    entrer = input("entre une lettre : ").lower()
    
    if entrer in dejaEssaye:
        print("deja éssayer")
    else:
        dejaEssaye.append(entrer)
        if entrer in mystere:
            for lettre in range (len(mystere)):  
                if mystere[lettre] == entrer:
                   tiret[lettre] = entrer
            print("lettre trouvée")
            if "_" not in tiret:
                print(" ".join(tiret))
                print("Gagné ! Le mot était :", mystere)
                break
        else:
            print("lettre non recconu")
            tentative -= 1

if tentative == 0:
    print("Perdu ! Le mot était :", mystere)

