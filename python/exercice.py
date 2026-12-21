#------------------------- Exercice 1 ---------------------
'''
v = ['A', 'E','I', 'O', 'U', 'Y']

for c in v:
    print(f"{c}", end=(" | "))
'''

#------------------------- Exercice 2 ---------------------
'''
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

#------------------------- Exercice 3 ---------------------
ans = []
s = 1000
for i in range(20):
    s += s * 0.02
    ans.append(s)

for i in range(20):
    print(f"anniversaire : {i+1} -> {ans[i]:.2f} dh")