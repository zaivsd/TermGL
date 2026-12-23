from tgl import *

init_display(60,30, " ")
set_target_fps(60)

fl = 10

distance = 2
speed = 10
while True:
    start_timer()

    point_3d = Vector3(15,-5, distance)
    point_2d = project(point_3d, fl)

    point_3d_1 = Vector3(-15, -5, 10)
    point_2d_1 = project(point_3d_1, fl)

    point_3d_2 = Vector3(0, 5, distance)
    point_2d_2 = project(point_3d_2, fl)

    if distance >= 20:
        go_back = True
    elif distance <= 2:
        go_back = False

    if go_back:
        distance -= speed * get_frame_time()
    else:
        distance += speed * get_frame_time()

    new_frame()
    if None not in (point_2d, point_2d_1, point_2d_2):
        draw_triangle(*point_2d, *point_2d_1, *point_2d_2, "@")
    draw_frame()
    
    end_timer()

    print("Moving vertices z coordinates : " + str(distance) + " ")
    print(get_fps())