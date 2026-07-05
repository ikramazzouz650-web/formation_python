from exo3 import*
def pre():
    liste=[]
    for i in range(2,50):
        if premier(i)==False:
            liste.append(i)
    return liste  
print(pre())