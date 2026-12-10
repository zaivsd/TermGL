from tgl import *

init_display(40, 20, " ")

set_target_fps(60)

radius_ = 0.0
speed = 20

shrink = False
while True:

    start_timer()

    radius = round(radius_)

    if radius >= 11:
        shrink = True
    elif radius <= 0:
        shrink = False

    if shrink:
        radius_ -= speed*get_frame_time()
    else:
        radius_ += speed*get_frame_time()

    new_frame()
    draw_triangle(20,7, 30,5, 20,radius**2, "U")
    # draw_circle(20,10, radius, ".")
    draw_frame()

    end_timer()

    print(get_fps())