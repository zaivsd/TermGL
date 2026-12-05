from tgl import *
from time import sleep

set_disp_size(80, 22)

i = 0
while True:
    new_frame()

    draw_rectangle(0, i, 3, 3, "#")
    draw_rec_outline(i, 0, 3, 3, "@")

    draw_frame()

    i += 1
    
    sleep(0.5)
