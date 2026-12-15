
while (1 == 1) :
    try :
        a = int(input("Saisir premier nombre : ")) # casting int("m")
        b = int(input("Saiair deuxiem nombre : "))

        print(f"{a} + {b} = {a+b}")
        print(f"{a} - {b} = {a-b}")
        print(f"{a} * {b} = {a*b}")
        print(f"{a} ^ {b} = {a ** b}")

        if(b != 0) :
            print(f"{a} / {b} = {a/b}")
        else :
            print("divion b != 0")  

    except :
        print("input not integer")





