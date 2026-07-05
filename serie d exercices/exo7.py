def remplacer(chaine):
    v="aeiouAEOIU"
    for i in chaine:
        if i in v:
           chaine= chaine.replace(i,"e")


    return chaine
print(remplacer("BONJOUR"))