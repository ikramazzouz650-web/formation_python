dic={}
dic=dict()
dic={"i":"ikram","s":{1,2,3},"t":(2,5),"l":[6,9]}
dic1=dic.copy()
dic["i"]#lire la cle i
dic["i"]="ik"#modification
dic["r"]="ra"#ajouter a la fin
print("les cles:",dic.keys())
print("les valeurs:",dic.values())
print("les cles et les valeurs:",dic.items())
del dic["r"]
val=dic.pop("i")#suprimer le couple de la cle i et retourner la cle
paire=dic.popitem()#supprimer le dernier couple
print(val)
print(paire)
#dic.clear()#supprimer tout les elemnts
print(dic.get("s",'c est un message d erreur'))
print("s" in dic)
print(dic)