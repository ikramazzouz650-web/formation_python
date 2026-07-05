import string
def alpha():
    dic={}
    alphabet_min=list(string.ascii_lowercase)
    for i in alphabet_min:
        cle=i
        dic[cle]=i.upper()
    return dic
print(alpha())