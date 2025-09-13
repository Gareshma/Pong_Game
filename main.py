import turtle
import winsound
import tkinter as tk
from tkinter import messagebox

# === CONSTANTS ===
BALL_SPEED = 2
WINNING_SCORE = 5

# === Game State ===
score_a = 0
score_b = 0
game_running = False

# === Screen Setup ===
window = turtle.Screen()
window.title("Pong Game")
window.bgcolor("black")
window.setup(width=800, height=600)
window.tracer(0)

# === Tkinter Root (for popup) ===
root = tk.Tk()
root.withdraw()

# === Paddles ===
def create_paddle(x, align_left=False):
    paddle = turtle.Turtle()
    paddle.speed(0)
    paddle.shape("square")
    paddle.color("white")
    paddle.penup()
    paddle.shapesize(stretch_wid=5, stretch_len=1)
    # Align left paddle exactly to window edge
    if align_left:
        paddle.goto(-390, 0)  # window width/2 = 400, paddle width/2 = 10
    else:
        paddle.goto(x, 0)
    return paddle

left_paddle = create_paddle(-390, align_left=True)
right_paddle = create_paddle(380)

# === Ball ===
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = 0
ball.dy = 0

# === Score Display ===
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A: 0  Player B: 0", align="center", font=("Arial", 24, "normal"))

# === Winner Display ===
winner_pen = turtle.Turtle()
winner_pen.speed(0)
winner_pen.color("yellow")
winner_pen.penup()
winner_pen.hideturtle()
winner_pen.goto(0, 0)

# === Countdown Display ===
countdown_pen = turtle.Turtle()
countdown_pen.speed(0)
countdown_pen.color("lime")
countdown_pen.penup()
countdown_pen.hideturtle()
countdown_pen.goto(0, 0)

# === Instructions ===
instructions_text = (
    "| Action         | Key       |\n"
    "|----------------|-----------|\n"
    "| Player A Up    | W         |\n"
    "| Player A Down  | S         |\n"
    "| Player B Up    | ↑ Arrow   |\n"
    "| Player B Down  | ↓ Arrow   |\n"
    "| Start Game     | SPACE     |\n"
    "| Restart Game   | R         |"
)

instructions_pen = turtle.Turtle()
instructions_pen.speed(0)
instructions_pen.color("cyan")
instructions_pen.penup()
instructions_pen.hideturtle()
instructions_pen.goto(0, 100)
instructions_pen.write(instructions_text, align="center", font=("Courier", 14, "normal"))

start_message_pen = turtle.Turtle()
start_message_pen.speed(0)
start_message_pen.color("cyan")
start_message_pen.penup()
start_message_pen.hideturtle()
start_message_pen.goto(0, -180)
start_message_pen.write("Press SPACE to START GAME!!!", align="center", font=("Arial", 16, "bold"))

# === Paddle Movement ===
def left_paddle_up():
    if left_paddle.ycor() < 250:
        left_paddle.sety(left_paddle.ycor() + 20)

def left_paddle_down():
    if left_paddle.ycor() > -250:
        left_paddle.sety(left_paddle.ycor() - 20)

def right_paddle_up():
    if right_paddle.ycor() < 250:
        right_paddle.sety(right_paddle.ycor() + 20)

def right_paddle_down():
    if right_paddle.ycor() > -250:
        right_paddle.sety(right_paddle.ycor() - 20)

# === Sound Effect ===
def play_bounce_sound():
    winsound.PlaySound("success.wav", winsound.SND_ASYNC)

# === Countdown ===
def countdown(callback):
    def show(count):
        countdown_pen.clear()
        if count > 0:
            countdown_pen.write(f"{count}", align="center", font=("Arial", 40, "bold"))
            window.ontimer(lambda: show(count - 1), 700)
        else:
            countdown_pen.write("GO!", align="center", font=("Arial", 30, "bold"))
            window.ontimer(lambda: (countdown_pen.clear(), callback()), 700)
    show(3)

# === Start Game ===
def start_game():
    global game_running, score_a, score_b
    if not game_running:
        score_a = 0
        score_b = 0
        ball.goto(0, 0)
        pen.clear()
        pen.write("Player A: 0  Player B: 0", align="center", font=("Arial", 24, "normal"))
        winner_pen.clear()
        instructions_pen.clear()
        start_message_pen.clear()
        game_running = True
        countdown(serve_ball)

# === Restart Game ===
def restart_game():
    global game_running, score_a, score_b
    score_a = 0
    score_b = 0
    ball.goto(0, 0)
    ball.dx = 0
    ball.dy = 0
    game_running = False
    pen.clear()
    pen.write("Player A: 0  Player B: 0", align="center", font=("Arial", 24, "normal"))
    winner_pen.clear()
    countdown_pen.clear()
    instructions_pen.goto(0, 100)
    instructions_pen.write(instructions_text, align="center", font=("Courier", 14, "normal"))
    start_message_pen.goto(0, -180)
    start_message_pen.clear()
    start_message_pen.write("Press SPACE to START GAME!!!", align="center", font=("Arial", 16, "bold"))

# === Serve Ball ===
def serve_ball():
    ball.dx = BALL_SPEED
    ball.dy = BALL_SPEED
    game_loop()

# === Game Loop ===
def game_loop():
    global score_a, score_b, game_running

    if not game_running:
        return

    window.update()

    # Move Ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Bounce Top/Bottom
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1
        play_bounce_sound()

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1
        play_bounce_sound()

    # Paddle Collisions
    if (360 < ball.xcor() < 380) and (right_paddle.ycor() - 50 < ball.ycor() < right_paddle.ycor() + 50):
        ball.setx(360)
        ball.dx *= -1
        play_bounce_sound()

    if (-390 < ball.xcor() < -370) and (left_paddle.ycor() - 50 < ball.ycor() < left_paddle.ycor() + 50):
        ball.setx(-370)
        ball.dx *= -1
        play_bounce_sound()

    # Missed Right → A scores
    if ball.xcor() > 390:
        score_a += 1
        pen.clear()
        pen.write(f"Player A: {score_a}  Player B: {score_b}", align="center", font=("Arial", 24, "normal"))
        ball.goto(0, 0)
        ball.dx = 0
        ball.dy = 0
        if score_a >= WINNING_SCORE:
            game_running = False
            winner_pen.write("Player A Wins!", align="center", font=("Arial", 30, "bold"))
            show_restart()
            return
        countdown(serve_ball)

    # Missed Left → B scores
    if ball.xcor() < -390:
        score_b += 1
        pen.clear()
        pen.write(f"Player A: {score_a}  Player B: {score_b}", align="center", font=("Arial", 24, "normal"))
        ball.goto(0, 0)
        ball.dx = 0
        ball.dy = 0
        if score_b >= WINNING_SCORE:
            game_running = False
            winner_pen.write("Player B Wins!", align="center", font=("Arial", 30, "bold"))
            show_restart()
            return
        countdown(serve_ball)

    window.ontimer(game_loop, 10)

# === Show restart prompt after win ===
def show_restart():
    start_message_pen.goto(0, -180)
    start_message_pen.clear()
    start_message_pen.write("Press R to RESTART", align="center", font=("Arial", 16, "bold"))

# === Keyboard Bindings ===
window.listen()
window.onkeypress(left_paddle_up, "w")
window.onkeypress(left_paddle_down, "s")
window.onkeypress(right_paddle_up, "Up")
window.onkeypress(right_paddle_down, "Down")
window.onkeypress(start_game, "space")
window.onkeypress(restart_game, "r")

# === Mainloop ===
window.mainloop()
