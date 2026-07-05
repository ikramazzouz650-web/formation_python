def premier(n):
    var=False
    for i in range(2,int(n/2)+1):
        if n%i==0:
            var=True
            break
            
    return var
   
print(premier(4))
        