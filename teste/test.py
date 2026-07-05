from tkinter import*
from tkinter import font
from tkinter import ttk
fenetre=Tk()
fenetre.title("Test")
fenetre.geometry("900x700+400+90")
fenetre.resizable(True,True)
fenetre.configure(bg="lightblue")
Label(fenetre, text="Nom :",bg="lightblue").grid(row=0, column=0, padx=5, pady=5, sticky="e")
Entry(fenetre,bg="grey",font=("Helvetica", 14)).grid(row=0, column=1, padx=5, pady=5)
Label(fenetre, text="sexe :",bg="lightblue").grid(row=0, column=2, padx=5, pady=5, sticky="e")
listesexe=["Masculin","fiminin"]
listecombo=ttk.Combobox(fenetre,values=listesexe)
listecombo.grid(row=0, column=3, padx=5, pady=5,sticky="e")
Label(fenetre, text="Age :",bg="lightblue").grid(row=1, column=0, sticky="e")
choix = IntVar() 
radio1 = Radiobutton(fenetre, text="15-25 ans", variable=choix, value=1, bg="lightblue",anchor=CENTER)
radio2 = Radiobutton(fenetre, text="26-35 ans", variable=choix, value=2,bg="lightblue",anchor=CENTER)
radio3 = Radiobutton(fenetre, text="36-50 ans", variable=choix, value=3,bg="lightblue",anchor=CENTER)
radio4 = Radiobutton(fenetre, text="+50 ans", variable=choix, value=4,bg="lightblue",anchor=CENTER)
radio1.grid(row=2, column=0, sticky="news")
radio2.grid(row=2, column=1 ,sticky="news")
radio3.grid(row=2, column=2, sticky="news")
radio4.grid(row=2, column=4, sticky="news")
choix1 = IntVar()

Label(fenetre, text="Taille  :",bg="lightblue").grid(row=3, column=0, padx=5, pady=5, sticky="w")
Entry(fenetre,bg="grey",font=("Helvetica", 14)).grid(row=3, column=1, padx=5, pady=5,sticky="e")
Label(fenetre, text="cm",bg="lightblue").grid(row=3, column=2, padx=5, pady=5, sticky="w")
Label(fenetre, text="cheveux :",bg="lightblue").grid(row=3, column=3, pady=5, sticky="e")
listesexe=["blond","noire"]
listecombo=ttk.Combobox(fenetre,values=listesexe)
listecombo.grid(row=3, column=4, pady=20,sticky="e")
def action_bouton():
    button1.config(bg="red")
button1 = Button(fenetre, text="OK", command=action_bouton)
button1.grid(row=4, column=2, pady=5, sticky="e")
button1 = Button(fenetre, text="Annuler", command=action_bouton)
button1.grid(row=4, column=3, pady=5, sticky="e")

frame = Frame(fenetre, bg="grey", bd=5, relief="groove",)
frame.grid(row=5,padx=10, pady=10)

fenetre.mainloop()