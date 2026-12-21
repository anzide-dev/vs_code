#---------------------------------- Exercice 1 ----------------------------------
'''
v = ['A', 'E','I', 'O', 'U', 'Y']

for c in v:
    print(f"{c}", end=(" | "))
'''

#---------------------------------- Exercice 2 ----------------------------------
'''
#definir tableau et leur size et la valeur de s 
num = []
size = 10

# remplir le tableau
for n in range(size):
    num.append(int(input("Saisir un nombre : ")))

s = 0
p = 1

# calucler la somme 
for i in range(size):
    s += num[i]
    p *= num[i]

print(f"Les nombres : {num}")
print("la somme est : ", s)
print(f"le moyenne est : {s/size:.2f}", )
'''


#---------------------------------- Exercice 3 ----------------------------------
'''
#definir tableau et leur size et la valeur de s 
ans = []
size = 20
s = 1000

for i in range(size):
    s += s * 0.02
    ans.append(s)

for i in range(20):
    print(f"anniversaire : {i+1} -> {ans[i]:.2f} dh")
'''

#---------------------------------- Exercice 4 ----------------------------------

#definir le tableau et leur size
num = []
size = 10
i = 1

# remplir le tableau
while i <= size:
    value = input(f"Saisir un nombre {i} : ").strip()

    # user not entre any value
    if not value :
        print("Nombre est obligatoire !")
        continue

    try :
        num.append(int(value))
        i += 1
    except ValueError :
        print("! Le nombre doit etre Integer ")


# max,min est le premier nombre 
max = num[0]
min = num[0]

# determiner max, min nombre 
for i in range(size):
    if(num[i] > max): 
        max = num[i]
    if(num[i] < min):
        min = num[i]


print("\n********************** Result **********************\n")

print(f"nums : {num}")
print(f"le maximum nombre : {max}")
print(f"le minimum nombre : {min}")

print("\n\n")