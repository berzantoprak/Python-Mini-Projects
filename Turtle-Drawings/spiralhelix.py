import os

os.environ["TCL_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ["TK_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

import turtle

import turtle

turtle_screen=turtle.Screen()
turtle_screen.bgcolor("black")
turtle_screen.title("python turtle")
''''
turtle_instance=turtle.Turtle()
turtle_instance.color("blue")

turtle_instance.circle(100)  # daire yarıçapı
'''

turtle_instance=turtle.Turtle()
turtle_instance.color("blue")
turtle_colors=["red","purple","blue","green","orange","yellow"]

for i in range(15):
    turtle_instance.color(turtle_colors[i % 6])
    turtle_instance.circle(10*i)
    turtle_instance.circle(-10*i)
    turtle_instance.left(i)
turtle.done()   # oyunlar için bu kullanıır ( turtle.mainloop() )







