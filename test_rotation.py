from tgl import *

init_display(60, 30, ".")
set_target_fps(60)

fl = 10

center_3d = Vector3(0, 0, 10)
center_2d = project(center_3d, fl)

rotation = 5
point_3d = Vector3(10, 0, 10)

while True:
    start_timer()

    point_3d = rotate_z(point_3d, rotation * get_frame_time())
    point_2d = project(point_3d, fl)

    new_frame()
    if point_2d != None and None not in point_2d:
        draw_line(*center_2d, *point_2d, "@")
    draw_frame()

    end_timer()

    print("x : " + str(point_3d.x))
    print("y : " + str(point_3d.y))
    print("z : " + str(point_3d.z))