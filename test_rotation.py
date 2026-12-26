from tgl import *

display_width = 60
display_height = 30

init_display(display_width, display_height, ".")
set_target_fps(60)

fl = 10
rotation = 5
point_3d = Vector3(10, 0, 10)

while True:
    start_timer()

    point_3d = rotate_z(point_3d, rotation * get_frame_time())
    point_2d = project(point_3d, fl)

    new_frame()
    if point_2d != None and None not in point_2d:
        draw_line(display_width//2, display_height//2, *point_2d, "@")
    draw_frame()

    end_timer()

    print(get_fps())