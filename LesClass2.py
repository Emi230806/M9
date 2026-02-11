from cours_de_git import bonjour
import matplotlib.pyplot as plt
import numpy as np 

#importer une fontion d'un autre fichier
#jamais nommer une fonction de même que la librairie standard
##Un dossier racine, un fichier main, 
bonjour("Emi")

plt_data = [1, 2, 3, 4, 5]
plt.plot(plt_data)
plt.title('exemple graphique')
plt.show()

