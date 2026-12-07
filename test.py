from tgl import *
from time import sleep

init_disp(40, 20, " ")

r = 0
s = False

while True:

    if r == 8:
        s = True
    elif r == 0:
        s = False

    new_frame()
    draw_circ_outline(10,10, r, "O")
    draw_frame()

    if s:
        r -= 1
    else:
        r += 1

    sleep(0.1)