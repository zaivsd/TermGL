from tgl import *

init_display(60,30, " ")
set_target_fps(100)

while True:
    start_timer()

    new_frame()
    draw_frame()

    end_timer()

    print(get_fps())
    print(get_frame_time())
