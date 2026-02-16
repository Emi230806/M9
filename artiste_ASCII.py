print("bienvenu artiste ASCII")
print("Choisissez une forme géométrique : \n 1. Carré plein\n 2. Carré vide\n 3. Triangle plein\n 4. Triangle vide\n 5. Losange plein\n 6. Losange vide\n 7. Quitter le programme")
forme = int(input("Votre choix (1 - 7) : "))
taille = int(input("Choisissez la taille désiré : "))
if forme == 1 :
    for i in range(taille) :
        print("*" * taille)
elif forme == 2 :
    print("*" * taille) #première ligne
    for i in range(taille - 2) :    #taille-2 pour exclure les bords
        print("*" + " " * (taille-2) + "*")  #print les bords et l'intérieur vide
    print("*" * taille) #dernière ligne
elif forme == 3 :
    for i in range(1, taille + 1) :  #commence à 1 et fini à taille
        print("*" * i)  #c'est pour ca qu'on prend i et pas taille, car i prend la valeur requise de 1 à taille
elif forme == 4 :
    print("*")
    print("**")
    for i in range(3, taille) :
        print("*" + " " * (i-2) + "*" )
    print("*" * taille)
elif forme == 5 :
    
            