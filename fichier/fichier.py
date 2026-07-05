with open("fichier/exempl.txt","w") as fichier:
   fichier.write("bonjourr")

with open("fichier/exempl.txt","a") as fichier:
   fichier.write("\nbonjour")
ligne=["\npremier\n","deusieme\n","troisieme\n"]
with open("fichier/exempl.txt","a") as fichier:
   fichier.writelines(ligne)
with open("fichier/exempl.txt","r") as fichier:
    contenu=fichier.read()
print(contenu)

