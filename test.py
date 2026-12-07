from tgl import *
from time import sleep

init_disp(40, 20, " ")

p = 0
r = 0
s = False
s1 = False

while True:

    if r == 8:
        s = True
    elif r == 0:
        s = False

    if p == 20:
        s1 = True
    elif p == 0:
        s1 = False

    new_frame()
    draw_circle(10,10, r, ".")
    draw_rec_outline(p, 10, 4, 4, "#")
    draw_frame()

    if s:
        r -= 1
    else:
        r += 1

    if s1:
        p -= 1
    else:
        p += 1

    sleep(0.1)
