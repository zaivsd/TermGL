from tgl import *

init_display(60, 30, ".")
set_target_fps(60)

# check the cube sketch i've drawn
cube = [
    Vector3(-1, 1,-1),
    Vector3( 1, 1,-1),
    Vector3(-1,-1,-1),
    Vector3( 1,-1,-1),

    Vector3(-1, 1, 1),
    Vector3( 1, 1, 1),
    Vector3(-1,-1, 1),
    Vector3( 1,-1, 1)
]

focal_lenght = 10

rotation = 1
camera_offset = 0

while True:
    start_timer()

    cube_copy = []
    for i in range(len(cube)):
        vector = rotate_y(cube[i], rotation * get_frame_time())
        cube[i] = vector
        cube_copy.append(vector)

    cube_project = []
    for i in range(len(cube_copy)):
        cube_project.append(project(cube_copy[i], focal_lenght))

    new_frame()

    for point in cube_project:
        if point != None:
            draw_point(*point, "@")

    draw_frame()

    end_timer()

    print(get_fps())