import random
def jeux():
    a=random.randint(1,5)
    
    c=0
    while c<5:
        b=int(input("deviner le nombre : "))
        if b<a:
            print("trop bas")
        elif b>a:
            print("trop élevé")
        else:
            print("vous avez deviner le nombre")
            break
        c=c+1
    print(f"le nombre est : {a}")
jeux()