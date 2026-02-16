import tkinter as tk

def convertir_en_Fahrenheit():
    try:
        celsius = float(champ_temperature.get())
        fahrenheit = celsius * 9/5 + 32
        print(fahrenheit)
        print(f"la température en Fahrenheit est : {fahrenheit}")
    except ValueError:
        print("Entrée invalide")

def convertir_en_Celsius():
    try:
        fahrenheit = float(champ_temperature.get())
        celsius = (fahrenheit - 32) * 5/9
        print(f"la température en Celsius est : {celsius}")
    except ValueError:
        print("Entrée invalide")

fenetre = tk.Tk()
fenetre.title("Conversion de Celsius en Fahrenheit vis versa")

etiquette_celsius = tk.Label(fenetre, text = "Température à convertir : ")
champ_temperature = tk.Entry(fenetre)
bouton_c_to_f = tk.Button(fenetre, text = "Convertir en Fahrenheit", command = convertir_en_Fahrenheit)
bouton_f_to_c = tk.Button(fenetre, text = "Convertir en Celsius", command = convertir_en_Celsius)

etiquette_celsius.pack()
champ_temperature.pack()
bouton_c_to_f.pack()
bouton_f_to_c.pack()


fenetre.mainloop()
