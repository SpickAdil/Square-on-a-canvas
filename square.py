import turtle

turtle.Screen().bgcolor("Black")

sc = turtle.Screen()
sc.setup(1500, 1000)

turtle.title("Welcome to turtle Window")

board = turtle.Turtle()

board.speed(2)
board.pensize(5)
board.pencolor("White")

for i in range(5):
    board.forward(100)
    board.left(72)
    board.forward(100)
    board.right(144)
