import os
import shutil
import tkinter
from tkinter import messagebox

def classer():
    dos = enter.get()
    if not (os.path.exists(dos)):
        messagebox.showerror("Erreur","Dossier introuvable")
        return
    
    else:
        elements=os.listdir(dos)
        print(elements)
        elementsL=tkinter.Label(menu,text=os.listdir(dos))
        elementsL.pack()

    dossiers=["/documents","/images","/musiques","/vidéos",]
    for i in range(0,len(dossiers)):
        os.makedirs((dos+dossiers[i]),exist_ok=True)

    extensions={"/documents":[".txt",".docx",".word",".odt",".pdf"],"/images":[".jpg",".peg",".img",".jpeg",".png"],"/musiques":[".ogg",".mp3"],"/vidéos":[".mp4",".mpeg"]}

    for element in os.listdir(dos):
        for key, ext in extensions.items():
            if os.path.splitext(element)[1] in ext:
                shutil.move(dos+"/"+element,dos+key)


    print("========================================")
    print("Votre dossier est à present classé")
    print("========================================")

menu=tkinter.Tk()
menu.geometry("800x600")
help=tkinter.Label(menu,text="pour connaître l'emplacement du dossier, faire:\nEntrez dans le dossier et faites un clic droit;\nEnsuite choisisez propriétés\nEnsuite faites un copier coller du chemin ici et complétez le par /+nom_du_dossier\n")
help.pack()

enter=tkinter.Entry(menu,width=50)
enter.pack()

classer=tkinter.Button(menu,text="Classer",command=classer)
classer.pack()

menu.mainloop()