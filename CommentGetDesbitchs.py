#identification due l'homme 
age = int(input("Quel est votre âge ? "))
taille = int(input("Quelle est votre taille en pieds ?"))
body_count = int(input("Combien de partenaires sexuels avez-vous eu ? "))
ethnicite = input("Quelle est votre ethnicité ? ")
profession = input("Quelle est votre profession ? ")
revenu = int(input("Quel est votre revenu annuel en dollars ? "))
ville = input("Dans quelle ville habitez-vous ? ")

age_f = int(input("Quel est votre âge ? "))
taille_f = int(input("Quelle est votre taille en pieds ?"))
body_count_f = int(input("Combien de partenaires sexuels avez-vous eu ? "))
ethnicite_f = input("Quelle est votre ethnicité ? ")
profession_f = input("Quelle est votre profession ? ")
revenu_f = int(input("Quel est votre revenu annuel en dollars ? "))
ville_f = input("Dans quelle ville habitez-vous ? ")

#age
if age > 18 and age_f < 18 :
    print(f"Tu est un pédophile !, elle a {age_f} ans et tu en as {age} ans.")
elif age > age_f+10 :
    print(f"Tu est un déchet humain !, elle a {age_f} ans et tu en as {age} ans.")
else :
    print(f"Âge correct, tu as {age} ans et elle en a {age_f} ans.")

#taille
if taille < taille_f :
    print(f"My bad short king, mais tu get pas des bitchs")
elif taille > taille_f+


