from math import*
def equation(a,b,c):

    print(f"l'equation est:{a}x²+{b}x+{c}=0")
    if a!=0:
            d=(b**2)-(4*a*c)
            if d>1:
               x1=(sqrt(d)-b)/(2*a)
               x2=(-b-sqrt(d))/(2*a)
               print(f"les solutions de l'equation sont: x1= {x1} et x2= {x2}")
            elif d<0:
               print("il n'existe aucune solution")
            else:
                x0=-b/(2*a)
                print(f"la solution de l'equation est: x0= {x0}")
            
equation(1,4,3)