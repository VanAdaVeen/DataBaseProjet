from datetime import date, timedelta
import calendar
        
def jours_depuis_fevrier():
    aujourd_hui = date.today()
    debut = date(aujourd_hui.year, 2, 1)
    
    resultat = []
    courant = debut
    while courant <= aujourd_hui:
        resultat.append(courant)
        courant += timedelta(days=1)
    return resultat
    
def fins_de_mois_jusqu_ajd():
    aujourd_hui = date.today()
    annee = aujourd_hui.year
    resultat = []
    for m in range(2, aujourd_hui.month):
        dernier_jour = calendar.monthrange(annee, m)[1]
        resultat.append(date(annee, m, dernier_jour))
    resultat.append(aujourd_hui)
    return resultat
    
def fins_de_semaine_jusqu_ajd():
    aujourd_hui = date.today()
    annee = aujourd_hui.year
    
    # Trouver le premier dimanche de février (= 1ère semaine se finissant en février)
    d = date(annee, 2, 1)
    decalage = (6 - d.weekday()) % 7  # weekday: lundi=0, dimanche=6
    premier_dimanche = d + timedelta(days=decalage)
    
    resultat = []
    courant = premier_dimanche
    while courant < aujourd_hui:
        resultat.append(courant)
        courant += timedelta(days=7)
    resultat.append(aujourd_hui)
    return resultat