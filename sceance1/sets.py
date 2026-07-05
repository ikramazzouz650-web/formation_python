s={1,"bonjour","A",5,(2,3)}
se={1245,"hello"}
print(len(s))
s.add("ok")
s.remove((2,3))
a=s.pop()#supprimer et stocker l element supprimer dans a (il supprime aleatoire)
print("A" in s)

for elemnt in s:
    print(elemnt)
print(s|se)#union
print(s.union(se))#union
print(s & se)#intersection
print(s-se)#difference
print(s^se)#diffrence symetrique
print(s)
