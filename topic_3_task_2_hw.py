import turtle

screen = turtle.Screen()
t = turtle.Turtle()
t.speed(0)

depth = int(input("Enter recursion level: "))

def koch_side(n, size):
    if n == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_side(n - 1, size / 3)
            t.left(angle)

def koch_snowflake(n, size=300):
    for _ in range(3):
        koch_side(n, size)
        t.right(120)

koch_snowflake(depth)
screen.mainloop()

