# exercice 1 
print("--------------------------------------------- Exercice 1 -------------------------------------------------------\n")

#a
print("Afficher les nombres de 1 a 10")
for n in range(1,11) :
    print(f"{n}", end=" -- ")

#b
print("\n\nAffiche les nombres pairs de 2 a 20")
for n in range(2,21, 2):
    print(f"{n}", end=" -- ")

#c

print("\n\nAffiche les mutliples de 5 entre 0 a 50")

for n in range(51):
    if(n % 5 == 0) :
        print(f"{n}", end=" -- ")


# Exercie 2 
print("\n\n--------------------------------------------- Exercice 2 -------------------------------------------------------\n")

n = 1
while (n < 10 or n > 20) :
    n = int(input("Saisir une valeur entere (10, 20) : "))
    if n < 10 :
        print("plus grand")
    elif n > 20:
        print("plus petit")
    else : 
        print("Bien ")


# Exercice 3
print("\n--------------------------------------------- Exercice 3 -------------------------------------------------------\n")

N = int(input("Saisir un nombre : "))

for i in range(1, 11):
    print(f"{N+i}", end=" ----- ")
