''''

# iç içe geçmiş kareler (küçük  bir animasyon)
import os

os.environ["TCL_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ["TK_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

import turtle

#######
import turtle

turtle_screen=turtle.Screen()
turtle_screen.bgcolor("light green")
turtle_screen.title("turtle python")

turtle_instance=turtle.Turtle()
turtle_instance.color("blue")  # turtle rengini belirleme

def shrinkingsqaure(size):
    for i in range(4):
        turtle_instance.forward(size)
        turtle_instance.left(90)
        size = size-5

shrinkingsqaure(150)
shrinkingsqaure(130)
shrinkingsqaure(110)
shrinkingsqaure(90)
shrinkingsqaure(80)
shrinkingsqaure(60)
shrinkingsqaure(40)
shrinkingsqaure(20)
shrinkingsqaure(10)

turtle.done()



''''''