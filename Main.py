from sense_hat import SenseHat

import random
import time

sense = SenseHat()

RED = (255,0,0)
GREEN = (0,255,0)
WHITE = (255,255,255)
BLACK = (0,0,0)


# x= lit pixel, . = off

UP =[
    "...XX...",
    "..XXXX..",
    ".XXXXXX.",
    "XXXXXXXX",
    "...XX...",
    "...XX...",
    "...XX...",
    "...XX..."
]

DOWN = UP[::-1] #
LEFT = ["".join(col)for col in zip(*UP)]
RIGHT = [row[::-1] for row in LEFT]

ARROWS = {"up":UP, "down":DOWN, "left":LEFT, "right":RIGHT}

BROKEN_HEART = [
    "........",
    ".XX..XX.",
    "XXXXXXXX",
    "XXX.XXXX",
    "XXXX.XXX",
    ".XXX.XX.",
    "..XX.X..",
    "...X...."
]

def draw(picture, colour):
    pixels = []
    for row in picture:
        for ch in row:
            pixels.append(colour if ch == "X" else BLACK)
            
    
    sense.set_pixels(pixels)

def get_move():
    while True:
        event = sense.stick.wait_for_event()
        if event.action == "pressed":
            return event.direction

def play():
    score = 0
    wrong = 0

    while wrong < 3:
        direction = random.choice(list(ARROWS))
        sense.stick.get_events()
        draw(ARROWS[direction],WHITE)

        if get_move() == direction:
            score += 1
            sense.clear(GREEN)
        else:
            wrong += 1
            draw(BROKEN_HEART,RED)

        time.sleep(0.5)

    sense.clear()
    sense.show_message("Score" + str(score))

try:
    while True:
        play()

        sense.show_message("Play again? Up=Yes Down=No", scroll_speed=0.05)
        answer = get_move()
        while answer not in ("up", "down"):
            answer = get_move()

        if answer == "down":
            break

finally:
    sense.clear()