class Date:
    def __init__(self, année, mois, jour) :
        self.année = année
        self.mois = mois
        self.jour = jour
    def afficher(self) :
        print(f"La date est le {self.jour}/{self.mois}/{self.année}")
    def is_leap_years(self) :
        if (self.année % 4 == 0 and self.année % 100 != 0) or (self.année % 400 == 0) :
            return True
        else :
            return False
    def days_in_month(self) :
        if self.mois in [1, 3, 5, 7, 8, 10, 12] :
            return 31
        elif self.mois in [4, 6, 9, 11] :
            return 30
        elif self.mois == 2 :
            if self.is_leap_years() :
                return 29
            else :
                return 28
    
date1 = Date(2025, 6, 13)
date2 = Date(2024, 12, 25)
date1.afficher()
date2.afficher()
if date1.is_leap_years():
    print(f"{date1.année} est une année bissextile.")
else:
    print(f"{date1.année} n'est pas une année bissextile.")

if date2.is_leap_years():
    print(f"{date2.année} est une année bissextile.")
else:
    print(f"{date2.année} n'est pas une année bissextile.")
print(f"Le mois du {date1.mois} a {date1.days_in_month()} jours.")
print(f"Le mois du {date2.mois} a {date2.days_in_month()} jours.")