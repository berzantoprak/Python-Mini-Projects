import os

os.environ["TCL_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ["TK_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

import tkinter
# window

window=tkinter.Tk()
window.title("pyhon ile arayüz oluşturma ")
window.minsize(width=600,height=299)


# label
my_label=tkinter.Label(text="this is a label")
my_label.config(bg="white",fg="black")
my_label.pack()


window.mainloop()
