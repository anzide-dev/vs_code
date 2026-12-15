#----------------------------------------- Exercice 1 -----------------------------------------
def calculer_prix(quantite, prix):
    return quantite*prix

#----------------------------------------- Exercice 2 -----------------------------------------
def verifier_nombre(n):
    if n > 0 :
        return "Positif"
    elif n < 0 :
        return "Negatif"
    else:
        return "Nul"

#-------------------------------- Exercice 3 -----------------------------------------
def calculer_moyenne(n1, n2, n3):
    return (n1+n2+n3) / 3

def afficher_resultat(moyenne):
    if moyenne >= 10 :
        return "Admis"
    else:
        return "Non Admis"

#----------------------------------------- Exercice 4 -----------------------------------------
def calculer_frais(age):
    if age < 18 :
        return 100
    elif age >= 18 and age <= 25 :
        return 150
    elif age > 25 :
        return 200
    
#----------------------------------------- Exercice 5 -----------------------------------------
def est_premier(n):    
    if n <= 1 :
        return False

    for i in range(2,n):
        if n % i == 0 :
            return False

    return True

#----------------------------------------- Exercice 6 -----------------------------------------
def saisir_note(order):
    # initial n pour entre la boucle 
    n = int(input(f"Donner la Note {order} : "))

    while n < 0 or n > 20 :
      n = int(input(f"Note invalid, Donner la Note {order} entre (0..20) : "))

    return n  


def determiner_resultat(moyenne):
    if moyenne >= 16 :
        return "Excellent"
    elif moyenne >= 14 :
        return "Bien"
    elif moyenne >= 12 :
        return "Assez bien"
    elif moyenne >= 10 :
        return "Passable"
    else :
        return "Non admis"
    