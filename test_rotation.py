from tgl import *

screen_width = 60
screen_height = 30

init_display(screen_width, screen_height, " ")
set_target_fps(60)

fl = 10

center_3d = Vector3(0, 0, 1)
center_2d = project(center_3d, fl)

rotation = 5
point_3d = Vector3(20, 0, 5)

camera_offset = 15 # without this the vector would rotate on the x axis passing the camera
while True:
    start_timer()

    point_3d = rotate_x(point_3d, rotation * get_frame_time())

    point_traslated = point_3d.copy()
    point_traslated.z += camera_offset
    
    point_2d = project(point_traslated, fl)

    new_frame()
    draw_line(0, screen_height//2, screen_width, screen_height//2, "-")

    if point_2d != None and None not in point_2d:
        draw_line(*center_2d, *point_2d, "@")
    draw_frame()

    end_timer()

    print("Vector rotating around the x axis")

    print("x : " + str(point_3d.x))
    print("y : " + str(point_3d.y))
    print("z : " + str(point_traslated.z))