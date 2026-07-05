#boucle for
for i in range(5) :
    print(i)
noms=["ikram","lyly","maissa"]
for i, nom in enumerate(noms) :
    print(i,nom)
#boucle while
c=0
while c<5 :
    print(c)
    c=c+1

for j in range(10) :
    if j==5 :
        break#break pour forcer l arret a l element 5 il va pas continue
    print(j)

for j in range(10) :
    if j==5 :
        continue#continue pour il n ecrit pas 5 et il continue d ecrire le reste
    print(j)
for j in range(10) :
    if j==5 :
       pass#continue pour il n ecrit pas 5 et il continue d ecrire le reste
    print(j)
