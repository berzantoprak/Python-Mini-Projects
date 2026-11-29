import os

os.environ["TCL_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ["TK_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

import tkinter
#window
window = tkinter.Tk()
window.title("Python Tkinter")
window.minsize(width=450, height=300)

# label
my_label=tkinter.Label(text="this is a label",font=('Arial',30,"italic")) # fond yazının kalınlığını belirliyor
my_label.config(bg="blue",fg="white")
my_label.pack()   # kordinat

# normalde fonksiyonu istediğimiz yere konuşlandırırız ama tkinterde buttonda önce tanımlanır
#def click_button():
    #print("button clicked")    #  butona tıklayınca ne yazsın

def click_button():
    user_input=my_entry.get()
    print(user_input)


# button
my_button=tkinter.Button(text="this is a button",command=click_button)
my_button.pack()

# entry    # kullanıcıdan yazı alma
my_entry=tkinter.Entry(width=20)
my_entry.pack()    # parametresi "side" yukarı, aşağı, sağa, sola
# my_entry.place(x=230,y=300)   # kordinatları nokta tahmini yapmamızı sağlar
# my _entry.grid(row=1,column=0) #kordinatları ızgara sistemi ile belirler (birim gibi düşün)
window.mainloop()


