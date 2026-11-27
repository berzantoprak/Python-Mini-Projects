import os

os.environ["TCL_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ["TK_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

import turtle

drawing_board = turtle.Screen()

import turtle

turtle_drawing=turtle.Screen()
turtle_drawing.bgcolor("light yellow")
turtle_drawing.title("python turtle")

# düz kare çizelim
'''
turtle_instance=turtle.Turtle()
turtle_instance.color("blue")
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)

turtle.mainloop()  
'''

# loop ile kare çizdirelim
''''
turtle_instance=turtle.Turtle()
for i in range(16):
    turtle_instance.forward(100)
    turtle_instance.left(80)
turtle.mainloop()

'''


# üçgen çizelim
''''
turtle_instance=turtle.Turtle()
turtle_instance.color("red")
turtle_instance.forward(50)
turtle_instance.left(135)
turtle_instance.forward(35)
turtle_instance.left(90)
turtle_instance.forward(35)
turtle.mainloop()
'''''

# loop ile poliygon oluşturalım kuralım
''''
turtle_instance=turtle.Turtle()
new_sides=6
angle=360/new_sides
sides_lenght=100
for i in range(new_sides):
    turtle_instance.right(angle)
    turtle_instance.forward(sides_lenght)

turtle.mainloop()

'''

turtle_instance=turtle.Turtle()
num_sides=8
angle=360/num_sides
sides_length=100
for i in range(num_sides):
    turtle_instance.right(angle)
    turtle_instance.forward(sides_length)
turtle.mainloop()



