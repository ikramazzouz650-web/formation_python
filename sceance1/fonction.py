def courrir():
    print("je cours tres vite")
courrir()
def add():
    a=2
    b=3
    c=a+b
    return c
print(add())
def saluer(nom,message="bonjour"):
    print(f"{message},{nom}!")
saluer("samy","bonjour")
saluer("samy",message="salut")
saluer("samy")
addi= lambda x: x+10 # fonction lambda
print(addi(5))
n=[1,2,3,4,5]
d=list(map(lambda x:x*2,n))#applique une fonction donner sur tout les elements d une sequance
print(d)
e=list(filter(lambda x: x%2==0,n))
print(e)
from fonc import*
print(div(10,5))
print(fact(10))
print(max(10,5))
print(aire(10,5))