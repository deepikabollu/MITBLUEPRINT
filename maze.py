import turtle
import random

import serial
import time
arduino = serial.Serial('/dev/cu.usbmodem14101', 9600)
time.sleep(2)
wn = turtle.Screen()
wn.bgcolor("black")
wn.title("Perfect Solvable Maze")
wn.setup(700, 700)

CELL_SIZE = 24
COLS = 21
ROWS = 21

OFFSET = - (COLS // 2) * CELL_SIZE

maze = [[1 for _ in range(COLS)] for _ in range(ROWS)]

def generate_maze(x,y):
    maze[y][x] = 0

    directions = [ (2, 0), (-2, 0), (0, 2), (0, -2)]
    random.shuffle(directions)
    
    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        if 0 <= nx < COLS and 0 <= ny < ROWS:
            if maze[ny][nx] == 1:
                maze[y+dy//2][x+dx//2] = 0
                generate_maze(nx, ny)

generate_maze(1,1)

maze[1][0] = 0
maze[ROWS-2][COLS-1] = 0

drawer = turtle.Turtle()
drawer.shape("square")
drawer.color("white")
drawer.penup()
drawer.speed(0)

walls = []

for y in range(ROWS):
    for x in range(COLS):
        if maze[y][x] == 1:
            screen_x = OFFSET + x * CELL_SIZE
            screen_y = OFFSET + y * CELL_SIZE
            drawer.goto(screen_x, screen_y)
            drawer.stamp()
            walls.append((screen_x, screen_y))

player = turtle.Turtle()
player.shape("turtle")
player.color("lime")
player.penup()
player.speed(0)

start_x = OFFSET + 1 * CELL_SIZE
start_y = OFFSET + 1 * CELL_SIZE
player.goto(start_x, start_y)

exit_x = OFFSET + (COLS - 1) * CELL_SIZE
exit_y = OFFSET + (ROWS - 2) * CELL_SIZE
MOVE = CELL_SIZE

def can_move(x, y):
    return (x,y) not in walls

def move_up():
    new_x = player.xcor() 
    new_y = player.ycor() + MOVE
    player.setheading(90)
    if can_move(new_x, new_y):
        player.goto(new_x, new_y)

def move_down():
    new_x = player.xcor()
    new_y = player.ycor() - MOVE
    player.setheading(270)
    if can_move(new_x, new_y):
        player.goto(new_x, new_y)

def move_left():
    new_x = player.xcor() - MOVE
    new_y = player.ycor()
    player.setheading(180)
    if can_move(new_x, new_y):
        player.goto(new_x, new_y)

def move_right():
    new_x = player.xcor() + MOVE
    new_y = player.ycor()
    player.setheading(0)
    if can_move(new_x, new_y):
        player.goto(new_x, new_y)

def check_win():
    if abs(player.xcor() - exit_x) < 1 and abs(player.ycor() - exit_y) < 1:
        print("YOU WIN")
        arduino.write(b"WIN\n")
        arduino.flush()


wn.listen()
wn.onkey(move_up, "Up")
wn.onkey(move_down, "Down")
wn.onkey(move_left, "Left")
wn.onkey(move_right, "Right")

wn.mainloop()
