from fct import *

#----------------------------------------- Exercice 1 -----------------------------------------
# for i in  range(2) :
#     print("\n")
#     quantite = int(input("Quntite: "))
#     prix_unitaire = float(input("Prix Unitaire en (DH): "))
#     prix_total = calculer_prix(quantite, prix_unitaire)

# print(f"Prix Total : {prix_total} DH ")

#----------------------------------------- Exercice 2 -----------------------------------------
# n = float(input("Donner un nombre : "))
# print(f"Resultat: {verifier_nombre(n)}")


#----------------------------------------- Exercice 3 -----------------------------------------
# def calculer_moyenne(n1, n2, n3):
#     return (n1+n2+n3) / 3

# def afficher_resultat(moyenne):
#     if moyenne >= 10 :
#         return "Admis"
#     else:
#         return "Non Admis"

# for i in range(3) :
#     print("\n")
#     n1 = float(input("Note 1  : "))
#     n2 = float(input("Note 2  : "))
#     n3 = float(input("Note 3  : "))
#     moyenne = calculer_moyenne(n1,n2,n3)

#     print(f"Moyenne : {moyenne:.2f}")
#     print(f"Resultat : {afficher_resultat(moyenne)}")
#     print("\n")

#----------------------------------------- Exercice 4 -----------------------------------------


# def calculer_frais(age):
#     if age < 18 :
#         return 100
#     elif age >= 18 and age <= 25 :
#         return 150
#     elif age > 25 :
#         return 200

# for i in range(3):

#     age = int(input("\nAge du condidat : "))
#     print(f"Frais d’inscription : {calculer_frais(age)} DH\n")


#----------------------------------------- Exercice 5 -----------------------------------------
# def est_premier(n):    
#     if n <= 1 :
#         return False

#     for i in range(2,n):
#         if n % i == 0 :
#             return False

#     return True

# for i in range(3):

#     n = int(input("\nDonner un nombre : "))

#     if est_premier(n) :
#         print(f"{n} est une nombre premier")
#     else:
#         print(f"{n} n'est pas un nombre premier\n")


#-------------------------------------------- Exercice 6 -------------------------------------------

nbr_stagiaire = int(input("Donner nombre de stagiaire : "))
nbr_admis = 0

for stgr in range(nbr_stagiaire):
    print(f"\nstagiaiare numero : [{stgr+1}]")

    moyenne = calculer_moyenne(saisir_note(1),saisir_note(2),saisir_note(3))

    if afficher_resultat(moyenne) == "Admis" :
        nbr_admis += 1

    print(f"appréciation : {determiner_resultat(moyenne)}")

nbr_non_admis = nbr_stagiaire - nbr_admis

print("\n\n************************** Resulat Final **************************")
print(f"\nnombre total de stagiaire : {nbr_stagiaire}")
print(f"nombre d'admis : {nbr_admis}")
print(f"nombre de non-admis: {nbr_non_admis}")

