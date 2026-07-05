class livre:
    def __init__(self,titre,auteur):
       self.titre=titre
       self.auteur=auteur
       self.disponible=True
    def __str__(self):
        print(f"Titre : {self.titre} ,Auteur : {self.auteur} ,Disponible : {self.disponible} .")
    def epmrunter(self):
        if self.disponible==False:
            print("Le livre est deja emprunter")
        else:
            self.disponible=False
    def retourner(self):
        if self.disponible:
             print("Le livre est deja disponible")
        else:
            self.disponible=True
livre1=livre("Le petit prince","Antoine")  
livre1.__str__()     
livre1.epmrunter()
livre1.__str__()  
livre1.retourner()
livre1.__str__()  
class membre:
    def __init__(self,nom):
        self.nom=nom
        self.emprunts=[]
    def emprunter_livre(self,livre):
        if livre.disponible:
            self.emprunts.append(livre.titre)
            livre.disponible=False
        else:
            print("le livre n est pas disponible")
    def retourner_livre(self,livre):
        if livre.disponible==False:
            self.emprunts.remove(livre.titre)
        else:
            print("le livre est deja disponible")
membre1=membre("ikram")
membre1.emprunter_livre(livre1)
print(membre1.emprunts)
membre1.retourner_livre(livre1)
print(membre1.emprunts)
class bibliotheque:
    def __init__(self,nom):
        self.nom=nom
        self.livres=[]
        self.membres=[]
    def ajouter_livre(self,livre):
        self.livres.append(livre.titre)
    def ajouter_membre(self,membre):
        self.membres.append(membre.nom) 
    def afficher_livre_disponible(self):
        for i in self.livres:
         print(i)
    def emprunter_livree(self,membre,livre):
        if livre.titre in self.livres:
               membre.emprunter_livre(livre)
               self.livres.remove(livre.titre)
               
    def retouner_livre(self,membre,livre):
        if not livre.titre in self.livres:
            membre.retourner_livre(livre)
            self.livres.append(livre.titre)
livre2=livre("nhggh","jhghj")
membre2=membre(",hgkjg;ukhk")

bib1=bibliotheque("nom")
bib1.ajouter_livre(livre1)
bib1.ajouter_livre(livre2)
bib1.ajouter_membre(membre1)
bib1.ajouter_membre(membre2)
bib1.afficher_livre_disponible()
bib1.emprunter_livree(membre2,livre2)
bib1.afficher_livre_disponible()
bib1.retouner_livre(membre2,livre2)
bib1.afficher_livre_disponible()