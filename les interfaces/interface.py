from tkinter import*
from tkinter import font
  # Nécessite Pillow

fenetre=Tk()#creation de la fentre
fenetre.title("titre")
fenetre.geometry("500x500+500+100")
"""fenetre.minsize(width=200,height=500)
fenetre.maxsize(width=500,height=700)"""
fenetre.resizable(True,True)
fenetre.configure(bg="green")
#fenetre.attributes("-fullscreen",True) mettre la fenetre en plein ecran
#icone=Tk.PhotoImage(file=r"C:\Users\pc\Pictures\CameraRoll\image.png")
#fenetre.iconphoto(False,icone)
"""Label(fenetre, text="Haut", bg="lightblue").pack(side="top", fill="x")
Label(fenetre, text="Gauche", bg="lightgreen").pack(side="left", fill="y")
Label(fenetre, text="Droite", bg="lightcoral").pack(side="right", fill="y")
Label(fenetre, text="Bas", bg="lightyellow").pack(side="bottom", fill="x")"""

"""Label(fenetre, text="Nom :").grid(row=0, column=0, padx=10, pady=5, sticky="e")
Entry(fenetre).grid(row=0, column=1, padx=10, pady=5)

Label(fenetre, text="Prénom :").grid(row=1, column=0, padx=10, pady=5, sticky="e")
Entry(fenetre).grid(row=1, column=1, padx=10, pady=5)

Button(fenetre, text="Valider").grid(row=2, column=0, columnspan=2, pady=10)"""

"""
Label(fenetre, text="Texte 1", bg="lightblue").place(x=50, y=50)
Label(fenetre, text="Texte 2", bg="lightgreen").place(relx=0.5, rely=0.5, anchor="center")
Label(fenetre, text="Texte 3", bg="lightcoral").place(relx=1.0, rely=1.0, anchor="se")
"""
label = Label(fenetre, text="Texte du label", font=("Helvetica", 16, "bold"), fg="black", bg="blue", borderwidth=3, relief="solid")
label.pack()  # Encadrer le label
label = Label(fenetre, text="Texte du label", font=("Helvetica", 16, "bold"), fg="black", bg="blue", padx=20, pady=10)
label.pack()  # ajouter un padding au label
label = Label(fenetre, text="Texte du label", font=("Helvetica", 16, "bold"), fg="black", bg="blue", anchor="w")
label.pack(fill="both")  # Remplir toute la largeur, anchor sert à aligner le texte
#Les valeurs possibles sont n,s,e,w, qui représentent resp le nord, sud, est et ouest.

# Créer une police avec le soulignement activé
font_souligne = font.Font(family="Helvetica", size=16, weight="bold", underline=True)
label = Label(fenetre, text="Texte du label", font=font_souligne, fg="black", bg="blue")
label.pack()  # Créer un label avec le texte souligné
label = Label(fenetre, text="Texte du label", font=("Helvetica", 16, "bold"), fg="black", bg="blue", underline=0)
label.pack()  # Souligner le premier caractère
label1= Label(fenetre, text="Texte du label", font=("Helvetica", 16, "bold"), fg="black", bg="blue", cursor="hand2")
label1.pack()  # Changer le curseur en forme de main
def on_label_click(event):
    label2.config(bg="red")  # Changer la couleur d'arrière-plan en rouge
label2 = Label(fenetre, text="Texte du label", font=("Helvetica", 16, "bold"), fg="black", bg="blue")
label2.pack()
label2.bind("<Button-1>", on_label_click)# Associer un clic gauche de la souris avec une action
texte_label = StringVar()
texte_label.set("Texte initial")
label_ = Label(fenetre, textvariable=texte_label, font=("Helvetica", 16, "bold"), fg="black", bg="blue")
label_.pack()
fenetre.after(3000, lambda: texte_label.set("Texte mis à jour"))# Modifier le texte après 3 secondes

def action_bouton():
    button1.config(bg="red")
button1 = Button(fenetre, text="Cliquez-moi", command=action_bouton)
button1.pack()

button = Button(fenetre, text="Envoyer",width=10, height=1, font=("Helvetica", 16, "bold"), fg="white", bg="blue")
button.pack()

# Ajouter une bordure au boutton 
button = Button(fenetre, text="Cliquez ici", borderwidth=10, relief="raised")
button.pack()

# Charger une image et la redimensionner


# Créer un bouton désactivé (disabled)
button = Button(fenetre, text="Désactivé", state=DISABLED)
button.pack()

entree = Entry(fenetre, width=30, bg="lightyellow", fg="blue", font=("Helvetica", 14))
entree.pack()

def afficher_texte():
    texte = entree.get()
    print("Texte saisi :", texte)
# Créer un champ Entry
entree = Entry(fenetre, width=30, bg="lightblue", fg="blue", font=("Helvetica", 14))
entree.pack()
# Créer un bouton pour afficher le texte
button = Button(fenetre, text="Afficher le texte", command=afficher_texte)
button.pack()

# Définir du texte dans le champ Entry
entree_ = Entry(fenetre, width=30, bg="lightyellow", fg="blue", font=("Helvetica", 14))
entree_.insert(0, "Texte par défaut")  # Ajoute du texte à la position 0
entree_.pack()

# Effacer le contenu du champ Entry après un délai de 5 secondes
fenetre.after(5000, lambda: entree.delete(0, END))  # Supprime tout le texte après 5 secondes

# Créer un champ Entry pour mot de passe
entree_mdp = Entry(fenetre, show="*")  # Affiche * à la place du texte
entree_mdp.pack()

# Créer un champ Entry désactivé (l'utilisateur ne peut pas saisir du texte)
entree_desactivee = Entry(fenetre, state=DISABLED)
entree_desactivee.pack()
# Créer un champ Entry en lecture seule (readonly)
entree_lecture_seule = Entry(fenetre)
entree_lecture_seule.insert(0, "Lecture seule")
entree_lecture_seule.config(state="readonly")  # Mode lecture seule
entree_lecture_seule.pack()

def valider_saisie(action, texte):
    if action == '1':  # '1' correspond à une insertion de texte
        return texte.isdigit()  # N'accepte que les chiffres
    return True  # Autorise toutes les suppressions de texte

# Enregistrer une fonction de validation
validation = fenetre.register(valider_saisie)

# Créer un champ Entry qui accepte uniquement des chiffres
entree_numerique = Entry(fenetre, validate="key", validatecommand=(validation, '%d', '%S'))
entree_numerique.pack()
fenetre.mainloop()#lancer la boucle d evenement principale
