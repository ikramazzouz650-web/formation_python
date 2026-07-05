try:
    nombre=int(input("entrer un nombre:"))
except ValueError:
    print("erreur:vous devez entrer un nombre")
finally:
    print("le nombre est",nombre)




