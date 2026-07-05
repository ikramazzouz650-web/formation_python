def calcule(phrase="bonjour 123!"):
    
    nbl=0
    nbc=0
    for i in phrase:
        if i.isalpha()==True:
           nbl+=1
        elif i.isdigit():
            nbc+=1

    return nbl,nbc
print(calcule())