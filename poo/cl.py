class comptebancaire:
    def __init__(self,titulaire,solde=0):
        self.titulaire=titulaire
        self.__solde=solde
    @property
    def solde_(self):
       
        print(self.__solde) 
    
    def solde(self,montant):
        if montant>=0:
            self.__solde=montant
            print(self.__solde)
        else:
            print("le solde ne peut pas etre negatif")

compte=comptebancaire("bob",500)
compte.solde_
