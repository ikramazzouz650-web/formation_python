nom={"asema","meriem","nina","rima","meriem","rima"}
print(nom)
age={23,21,20,25}
ville={"bejaia","alger","setif","blida"}
Nom=list(nom)
Age=list(age)
Ville=list(ville)
dic={}
for i in range(len(Nom)):
    part=Nom[i]
    dic[part]={"age":Age[i],"ville":Ville[i]}
dic["samy"]={"age":25,"ville":"bejaia"}
print(dic)
