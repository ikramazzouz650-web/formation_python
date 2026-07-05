#Les operations sur les listes

liste=["bonjour",2,152,2,2]

print("la longuer de la liste est:" ,len(liste))
print(liste[-1])#afficher le dernier element de la liste
print(liste[0])#afficher le premier element
print(liste.count(2))#nombre d'occurence
liste.append(19)#ajouter un element a la fin da la liste
liste.insert(1,"hello")#ajouter un elemnet a la position 1
liste.insert(0,"A")#ajouter un elemnt a la premiere position de la liste
print(liste.index("A"))#afficher la position de l element A
del liste[0] #supprimer l element de la position 0 ou la premiere position
liste.remove(19)#sipprimer l elemnt 19
var=liste.pop(0)#stocker l elemnet de la position 0 dans la variable var et on la supprime de la liste
print(var)#afficher la variable var
liste.reverse()#inverser tout les elements de la liste le dernier au premier ainsi de suite
print(liste)# afficher la liste

#trier les listes
list=[3,5,1,0,8,6]
list.sort(reverse=False)#trier la liste avec un ordre ascendent
print(list)
listt=[3,5,1,0,8,6]
listt.sort(reverse=True)#trier une liste avec un ordre descendent
print(listt)
list.clear()#transformer une  liste a une liste vide
print(list)
#Liste=list()