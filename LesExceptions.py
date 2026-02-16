class UtilisateurPasGentil(Exception) :
    pass

def demander_un_nombre() -> float:
    try :
        n = input("Entrez un nombre : ")
        x1 = float(n)
    except ValueError as e:
        print(f"ValueError : {e}")
        raise ValueError("Vous devez entrer un nombre valide.") from e  
    print(x1)  
    if x1 > 0 :
        return x1
    else :
        raise UtilisateurPasGentil("Le nombre doit être supérieur à zéro.")
    
def main():
    x = demander_un_nombre()
    x2 = 5 / x
    print(f"le nombre est : {x2}")

main()


    