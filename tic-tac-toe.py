import tkinter as tk
grille = [" ", " ", " ", " ", " ", " ", " ", " ", " "]
symbole_x="x"
symbole_o="o"
jeu_fini = False

def a_gagnerx(grille, symbole_x) :
    if grille[0] == "x" and grille[1] == "x" and grille[2]== "x":
        return True
    elif grille[3] == "x" and grille[4] == "x" and grille[5]== "x":
        return True
    elif grille[6] == "x" and grille[7] == "x" and grille[8]== "x":
        return True
    elif grille[0] == "x" and grille[3] == "x" and grille[6]== "x":
        return True
    elif grille[1] == "x" and grille[4] == "x" and grille[7]== "x":
        return True
    elif grille[2] == "x" and grille[5] == "x" and grille[8]== "x":
        return True
    elif grille[0] == "x" and grille[4] == "x" and grille[8]== "x":
        return True
    elif grille[2] == "x" and grille[4] == "x" and grille[6]== "x":
        return True
    return False

def a_gagnero(grille, symbole_o) :
    if grille[0] == "o" and grille[1] == "o" and grille[2]== "o":
        return True
    elif grille[3] == "o" and grille[4] == "o" and grille[5]== "o":
        return True
    elif grille[6] == "o" and grille[7] == "o" and grille[8]== "o":
        return True
    elif grille[0] == "o" and grille[3] == "o" and grille[6]== "o":
        return True
    elif grille[1] == "o" and grille[4] == "o" and grille[7]== "o":
        return True
    elif grille[2] == "o" and grille[5] == "o" and grille[8]== "o":
        return True
    elif grille[0] == "o" and grille[4] == "o" and grille[8]== "o":
        return True
    elif grille[2] == "o" and grille[4] == "o" and grille[6]== "o":
        return True
    return False

def ordi(grille,symbole_o) :

    global jeu_fini
    if jeu_fini:
        return
    
    # Ne pas laisser gagner X
    if grille[0] == "x" and grille[1] == "x"  and grille[2] == " " :
        pos_ordi = 2
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg = 'black')
    elif grille[8] == "x" and grille[5] == "x" and grille[2] == " " :
        pos_ordi = 2
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text='o', bg='snow', fg='black')
    elif grille[4] == "x" and grille[6] == "x" and grille[2] == " " :
        pos_ordi = 2
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text='o', bg='snow', fg ='black')
    elif grille[3] == "x" and grille[6] == "x" and grille[0] == " ":
        pos_ordi = 0
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[1] == "x" and grille[2] == "x" and grille[0] == " " :
        pos_ordi = 0
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[4] == "x" and grille[8] == "x" and grille[0] == " ":
        pos_ordi = 0
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg="snow", fg='black')
    elif grille[4] == "x" and grille[0] == "x" and grille[8] == " " :
        pos_ordi = 8
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[5] == "x" and grille[2] == "x" and grille[8] == " ":
        pos_ordi = 8
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[6] == "x" and grille[7] == "x" and grille[8] == " " :
        pos_ordi = 8
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg ="snow", fg = "black")
    elif grille[7] == "x" and grille[8] == "x" and grille[6] == " ":
        pos_ordi = 6
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[0] == "x" and grille[3] == "x" and grille[6] == " " :
        pos_ordi = 6
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[2] == "x" and grille[4] == "x" and grille[6] == " " :
        pos_ordi = 6
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg="snow", fg="black")
    elif grille[4] =="x" and grille[5] == "x" and grille[3] == " " :
        pos_ordi = 3
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg="snow", fg="black")
    elif grille[0] == "x" and grille[6] == "x" and grille[3] == " " :
        pos_ordi = 3
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg="snow", fg="black")
    elif grille[2] == "x" and grille[8] == "x" and grille[5] == " " :
        pos_ordi = 5
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text='o', bg='snow', fg='black')
    elif grille[4] == "x" and grille[3] == "x" and grille[5] == " " :
        pos_ordi = 5
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text='o', bg='snow', fg='black')
    elif grille[0] == "x" and grille[2] == "x" and grille[1] == " " :
        pos_ordi = 1
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[7] == "x" and grille[4] and grille[1] == " " :
        pos_ordi = 1
        grille[pos_ordi] = 'o'
        XOBoutons[pos_ordi].configure(text='o', bg='snow', fg='black')
    elif grille[8] == "x" and grille[6] == "x" and grille[7] == " " :
        pos_ordi = 7
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text='o', bg='snow', fg='black')
    elif grille[1] == "x" and grille[4] == "x" and grille[7] == " " :
        pos_ordi = 7
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text= "o", bg= "snow", fg= 'black')
    elif grille[8] == "x" and grille[0] == "x" and grille[4] == " " :
        pos_ordi = 4
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg="snow", fg="black")
    elif grille[2] == "x" and grille[6] == "x" and grille[4] == " " :
        pos_ordi = 4
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg="snow", fg="black")
    elif grille[1] == "x" and grille[7] == "x" and grille[4] == " " :
        pos_ordi = 4
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text='o', bg='snow', fg='black')

    #Si aucun danger et place libre
    elif grille[4] == " " :
        pos_ordi = 4
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[1] == " " :
        pos_ordi = 1
        grille[pos_ordi]="o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[3] == " "  :
        pos_ordi = 3
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[5] == " " :
        pos_ordi = 5
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')   
    elif grille[7] == " " :
        pos_ordi = 7
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[0] == " " :
        pos_ordi = 0
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[2] == " " :
        pos_ordi = 2
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[6] == " " :
        pos_ordi = 6
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')
    elif grille[8] == " " :
        pos_ordi = 8
        grille[pos_ordi] = "o"
        XOBoutons[pos_ordi].configure(text="o", bg='snow', fg='black')


    
def event_bouton(id):
    global jeu_fini
    if grille[id] != " " or jeu_fini :
        return
    grille[id] = symbole_x
    XOBoutons[id].configure(text="x", bg='snow', fg='black')
    if a_gagnerx(grille, symbole_x) :
        status_label.configure(text="Vous avez gagné!")
        jeu_fini = True
        return
    
    ordi(grille,symbole_o)
    if a_gagnero(grille, symbole_o) :
        status_label.configure(text="L'ordinateur a gagné!")
        jeu_fini = True
        return

def event_reset():
    global jeu_fini
    jeu_fini = False
    status_label.configure(text="Nouvelle partie! À vous de jouer.")
    for i in range(9):
        grille[i] = " "
        XOBoutons[i].configure(text="", bg='lightgray')


if __name__ == '__main__':
    root = tk.Tk()
    root.resizable(False, False)
    root.title("Tic Tac Toe")

    tk.Label(root, text="Tic Tac Toe", font=('Arial', 25)).pack()
    status_label = tk.Label(root, text="Tva perdre", font=('Arial', 15), bg='blue', fg='snow')
    status_label.pack(fill=tk.X)

    play_area = tk.Frame(root, width=300, height=300, bg='white')

    XOBoutons = []
    for y in range(1, 4):
        for x in range(1, 4):
            boutonId = ((y - 1) * 3) + x - 1
            #print(boutonId)
            bouton = tk.Button(play_area, text=str(boutonId), width=10, height=5, command=lambda id=boutonId: event_bouton(id))
            bouton.grid(row=y, column=x)
            XOBoutons.append(bouton)
    XOBoutons[0].configure(text="zéro", bg='snow', fg='black')

    play_area.pack(pady=10, padx=10)

    play_again_button = tk.Button(root, text='Nouvelle partie', font=('Arial', 15), command=event_reset)
    play_again_button.pack(pady=10)

    root.mainloop()
