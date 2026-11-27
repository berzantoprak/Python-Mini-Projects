import os

os.environ["TCL_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ["TK_LIBRARY"] = r"C:\Users\berza\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

import turtle

drawing_board = turtle.Screen()

import turtle
drawing_board=turtle.Screen()
drawing_board.bgcolor("light blue")
drawing_board.title("Python Turtle")

'''''
turtle_instance=turtle.Turtle()
turtle_instance.forward(100)   # 100 birim ileri
turtle_instance_2=turtle.Turtle() # 2.bir turtle çiz
turtle_instance_2.left(180) # derece
turtle_instance_2.forward(100)  # 100 birim ileri
'''

'''
# square(kare oluşturma)
turtle_instance=turtle.Turtle()
turtle_instance.forward(200)
turtle_instance.left(90)
turtle_instance.forward(200)
turtle_instance.left(90)
turtle_instance.forward(200)
turtle_instance.left(90)
turtle_instance.forward(200)
'''

'''''
# loop ile kare oluşturma 
turtle_instance = turtle.Turtle()
for i in range(4):
    turtle_instance.forward(50)
    turtle_instance.left(90)
turtle.done()
'''


'''''
#(üçgen)

turtle_instance=turtle.Turtle()
turtle_instance.forward(50)
turtle_instance.left(135)
turtle_instance.forward(35)
turtle_instance.left(90)
turtle_instance.forward(35)
turtle.done()

'''''




''''
#star(yıldız)
turtle_instance=turtle.Turtle()

for i in range(5):
    turtle_instance.right(144)
    turtle_instance.forward(300)

turtle.done()
'''

''''
# polygon
turtle_instance=turtle.Turtle()
num_sides=6   # kenar
angle=360.0/num_sides  # açı
side_length=100  # ne kadar ilerleyelim
for i in range(num_sides):
    turtle_instance.right(angle)
    turtle_instance.forward(side_length)
turtle.done()  # dikkat döngüde turtle.done() dışarıda kalıcak

''''