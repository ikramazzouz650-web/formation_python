class smartphone:
    def __init__(self,couleur,cout,baterie,nom):
        self.couleur=couleur
        self.cout=cout
        self.baterie=baterie
        self.nom=nom
    def appeler(self):
        print(f"appelle avec {self.nom}")
        self.baterie-=3
        print(self.baterie)
    def jouer(self):
        print("jouer")
        self.baterie-=5
        print(self.baterie)
oppo=smartphone("noire",50000,100,"oppo")
samsung=smartphone("bleu",30000,80,"samsung")
appele=smartphone("gris",90000,96,"appele")
oppo.appeler()
oppo.jouer()
samsung.jouer()
class vehicule:
    def __init__(self,marque,modele,nbrroue):
        self.marque=marque
        self.modele=modele
        self.nbrroue=nbrroue
    def afficher_info(self):
        print(f"vehicule de marque{self.marque} et modele {self.modele} et nombres de roures {self.nbrroue}")
    def crever(self):
        self.nbrroue-=1
        print(self.nbrroue)
class velo(vehicule):
    def __init__(self,marque,modele,nbrroue,couleur):
          super().__init__(marque,modele,nbrroue)
          self.couleur=couleur
    def peintre(self,coul):
        self.couleur=coul
        print(f"la nouvelle couleur est: {self.couleur}")
velo1=velo("nhy","hgghj",2,"noire")
velo1.afficher_info()
velo1.crever()
velo1.peintre("blanche")
class vehicul:
    def __init__(self,marque,vitesse):
        self.marque=marque
        self.vitesse=vitesse

    def accelrer(self):
        self.vitesse+=200
        print(self.vitesse)
    def afficher(self):
        print(f"vehicule de marque {self.marque} et de vitesse {self.vitesse}")
    def deplacer(self):
        print("le vehicule se deplace")
class electrique:
    def __init__(self,baterie):
        self.baterie=baterie
    def charger(self):
        self.baterie=100
        print(self.baterie)
class voiturelectrique(vehicul,electrique):
    def __init__(self,marque,vitesse,baterie):
        vehicul.__init__(self,marque,vitesse)
        electrique.__init__(self,baterie)
    def afficher(self):
        vehicul.afficher(self)
        print(f"la batrie est :{self.baterie}")
    def deplacer(self):
        print("la voiture se deplace")
class bateau(vehicul):
    def __init__(self,vitesse):
        self.vitesse=vitesse
b=bateau(150)
b.deplacer()
v1=voiturelectrique("tesla",180,70)
v1.afficher()
v1.accelrer()
v1.afficher()
v1.charger()
v1.afficher()
v1.deplacer()