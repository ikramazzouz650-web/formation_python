def caree(x):
    return x**2
print(caree(4))
def temperature(temp):
    if temp<10:
        print("trop froid")
    elif temp>25:
        print("trop chaud")
    else:
        print("agréable")
temperature(5)
def paire():
    for i in range(1,51):
        if i % 2==0:
            print(i)
paire()
def moyenne():
    liste=[]
    s=0
    for i in range(1,6):
       a=int (input("entrer un nombre"))
       liste.append(a)
       s=a+s
    print(liste)
    m=s/5
    print(m)
    liste.sort()
    print(liste)
moyenne()