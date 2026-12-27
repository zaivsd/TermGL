from tgl import *

init_display(50, 25, " ")
set_target_fps(60)

char = "#"

# check the cube sketch i've drawn
cube = [
    Vector3(-10, 10,-10),
    Vector3( 10, 10,-10),
    Vector3(-10,-10,-10),
    Vector3( 10,-10,-10),

    Vector3(-10, 10, 10),
    Vector3( 10, 10, 10),
    Vector3(-10,-10, 10),
    Vector3( 10,-10, 10)
]

focal_lenght = 30

rotation = 1
camera_offset = 40

while True:
    start_timer()

    cube_copy = []
    cube_project = []

    for i in range(len(cube)):
        vector = rotate_y(cube[i], rotation * get_frame_time())
        cube[i] = vector
        
        cube_copy.append(Vector3(vector.x, vector.y, vector.z + camera_offset))
        
        cube_project.append(project(cube_copy[i], focal_lenght))
        
    new_frame()
    # front face
    draw_line(*cube_project[0], *cube_project[1], char)
    draw_line(*cube_project[0], *cube_project[2], char)
    draw_line(*cube_project[1], *cube_project[3], char)
    draw_line(*cube_project[2], *cube_project[3], char)

    # connecting front and back faces
    draw_line(*cube_project[0], *cube_project[4], char)
    draw_line(*cube_project[1], *cube_project[5], char)
    draw_line(*cube_project[2], *cube_project[6], char)
    draw_line(*cube_project[3], *cube_project[7], char)

    # back face
    draw_line(*cube_project[4], *cube_project[5], char)
    draw_line(*cube_project[4], *cube_project[6], char)
    draw_line(*cube_project[5], *cube_project[7], char)
    draw_line(*cube_project[6], *cube_project[7], char)
    draw_frame()

    end_timer()

    print(get_fps())