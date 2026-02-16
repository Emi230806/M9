import random

class ChaineDeCaracteresException(Exception):
    """L'utilisateur a mit des lettres et pas un chiffre"""
    pass
    
class NombreNegatifException(Exception):
    """L'utilisateur a mit un nombre négatif"""
    pass

class LeDeuxiemeNombreEstPlusPetitException(Exception):
    """Le deuxième nombre est plus petit que le premier"""
    pass

class NombreHorsIntervalleException(Exception):
    """Le nombre entré est hors de l'intervalle défini"""
    pass

try :
    nb_1 = input("Entrez un nombre poisitif: ")
    nb_2 = input("Entrez un deuxième nombre positif, plus grand que le premier :  ")
    try:
        nb_1 = int(nb_1)
        nb_2 = int(nb_2)
    except ValueError:
        raise ChaineDeCaracteresException
    if nb_1 < 0 or nb_2 < 0 :
        raise NombreNegatifException
    if nb_2 <= nb_1 :
        raise LeDeuxiemeNombreEstPlusPetitException
    nombre_secret = random.randint(nb_1, nb_2)
    trouve = False 

    print("\n🎲 J'ai choisi un nombre, à toi de deviner !")

    while not trouve :
        try :
            essai = input(f"Entre un nombre entre {nb_1} et {nb_2} : ")
            try:
                essai = int(essai)
            except ValueError:
                raise ChaineDeCaracteresException
            if essai < 0 :
                raise NombreNegatifException
            if essai < nb_1 or essai > nb_2 :
                raise NombreHorsIntervalleException
            if essai < nombre_secret :
                print("C'est plus ! 🔼")
            elif essai > nombre_secret :
                print("C'est moins ! 🔽")
            else : 
                print("Bravo, tu as trouvé le nombre ! 🎉")
                trouve = True
        except ChaineDeCaracteresException :
            print("Erreur : Veuillez entrer un nombre valide.")
        except NombreNegatifException :
            print("Erreur : Veuillez entrer un nombre positif.")
        except NombreHorsIntervalleException :
            print(f"Erreur : Veuillez entrer un nombre entre {nb_1} et {nb_2}.")
    
except ChaineDeCaracteresException :
    print("erreur : Vous devez entrer des nombres")
except NombreNegatifException :
    print("erreur : Vous devez entrer des nombres positifs")
except LeDeuxiemeNombreEstPlusPetitException :
    print("erreur : Le deuxième nombre doit être plus grand que le premier")