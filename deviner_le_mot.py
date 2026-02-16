import random
mots = ["python", "programmation", "ordinateur", "developpeur"]
mot_secret = random.choice(mots)
essais = 8
lettres_trouvees = []

while essais > 0 :
    mot_afficher = ""
    for lettre_mot in mot_secret :
        if lettre_mot in lettres_trouvees :
            mot_afficher += lettre_mot
        else :
            mot_afficher += "_"
    print(f"Mot à deviner {mot_afficher}")
    print(f"Il te reste {essais} essais")

    if "_" not in mot_afficher :
        print("Bravo ! Tu as gagné")
        break
    
    lettre = input("Lettre ? : ").lower()
    
    if lettre in mot_secret :
        print("Bonne réponse !")
        lettres_trouvees.append(lettre)
    else :
        print("Raté !")
        essais -= 1
    if essais == 0 :
        print(f"Perdu :( le mot secret était : {mot_secret}")
    