def dire_bonjour(nom=None):
    # None = rien c'est passé
    if nom is None:
        print("Bonjour, tout le monde !")
    else:
        print(f"Bonjour, {nom} !")
    #si on oublie un return, sa retourne un None
def au_revoir(nom=None) :
    if nom is None :
        print("Au revoir")
    else :
        print(f"Au revoir {nom}")