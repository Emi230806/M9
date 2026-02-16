import random
pv = 100
victoires = 0
print("Bienvenue, aventurier ou aventurière ! 🏰 Tu commences avec 100 PV. Il te faut vaincre 5 monstres. Le choix (q) te permet de quitter le jeu à tout moment.")
while pv > 0 :
    degats_monstre = random.randint(15, 25)
    degats_fuite = random.randint(0, 5)
    gain_potion = random.randint(-10, 15)
    evenement = random.choice(["monstre", "potion magique", "monstre"])
    print("--- Nouveau tour ---")
    print(f"Tu as {pv} PV et tu a vaincu {victoires} monstres.")
    print("Tu avances dans la forêt sombre... 🌲")
    #Monstre
    if evenement == "monstre" :
        print(f"Un monstre apparaît ! il a une force équivalente à {degats_monstre} PV.")
        choix = input("Que fais-tu ? (c) te combattre, (f) Fuir, (q) Quitter : ")
        if choix == "c" :
            print("Tu choisis de combattre le monstre ! ⚔️")
            pv -= degats_monstre
            if pv > 0 :
                victoires += 1
                print("Tu as vaincu le monstre ! 🎉")
        elif choix == "f" :
            pv -= degats_fuite
            print(f"Tu fuis le combat et perds {degats_fuite} PV, il te reste {pv} PV.")
        elif choix == "q" :
            print("Tu as choisi de quitter le jeu. À bientôt ! 👋")
            break
    #Potion magique
    if evenement == "potion magique" :
        choix_p = input("tu trouve une potion magique veut tu la boire ? (o/n)")
        if choix_p == "o" :
            pv += gain_potion
            print(f"Tu bois la potion qui te redonne {gain_potion} PV, tu as maintenant {pv} PV.")
        elif choix_p == "n" :
            print("Tu décides de ne pas boire la potion.")
    #Fin du jeu 
    if victoires >= 5 :
        print("Félicitations ! Tu as vaincu 5 monstres et gagné le jeu ! 🏆")
        break
    if pv <= 0 :
        print("Tu as perdu tous tes PV. Game Over ! 🎮")