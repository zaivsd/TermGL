from tgl import *

init_display(60,30, " ")

fl = 10 # focal lenght
distance = 0
while True:
    new_frame()

    point_3d = Vector3(15,-5, distance)
    point_2d = project(point_3d, fl)

    point_3d_1 = Vector3(-15, -5, 10)
    point_2d_1 = project(point_3d_1, fl)

    point_3d_2 = Vector3(0, 5, distance)
    point_2d_2 = project(point_3d_2, fl)

    if None not in (point_2d, point_2d_1, point_2d_2):
        draw_triangle(*point_2d, *point_2d_1, *point_2d_2, "@")

    draw_frame()
    print("Furthest vertex z coordinate : " + str(distance) + " ")

    if distance >= 20:
        go_back = True
    elif distance <= 1:
        go_back = False

    if go_back:
        distance -= 1
    else:
        distance += 1

    time.sleep(0.1)