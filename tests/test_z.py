from tgl import *

init_display(120, 60, " ")
set_target_fps(60)

# see the z_sketch.png
z = [
    Vector3(-6, 6,-1),
    Vector3( 6, 6,-1),
    Vector3(-6, 4,-1),
    Vector3( 3, 4,-1),
    Vector3( 6, 4,-1),
    Vector3(-6,-4,-1),
    Vector3(-3,-4,-1),
    Vector3( 6,-4,-1),
    Vector3(-6,-6,-1),
    Vector3( 6,-6,-1),

    Vector3(-6, 6, 1),
    Vector3( 6, 6, 1),
    Vector3(-6, 4, 1),
    Vector3( 3, 4, 1),
    Vector3( 6, 4, 1),
    Vector3(-6,-4, 1),
    Vector3(-3,-4, 1),
    Vector3( 6,-4, 1),
    Vector3(-6,-6, 1),
    Vector3( 6,-6, 1)
]

char = "#"

focal_lenght = 30
camera_offset = 15

rotation = 1

while True:
    start_timer()

    z_copy = []
    z_project = []

    for i in range(len(z)):
        vector = z[i]
        # vector = rotate_x(vector, rotation * get_frame_time())
        vector = rotate_y(vector, rotation * get_frame_time())
        # vector = rotate_z(vector, rotation * get_frame_time())
        z[i] = vector

        z_copy.append(Vector3(vector.x, vector.y, vector.z + camera_offset))

        z_project.append(project(z_copy[i], focal_lenght))

    new_frame()
    draw_line(*z_project[0], *z_project[1], char)
    draw_line(*z_project[0], *z_project[2], char)
    draw_line(*z_project[1], *z_project[4], char)
    draw_line(*z_project[2], *z_project[3], char)
    draw_line(*z_project[3], *z_project[5], char)
    draw_line(*z_project[4], *z_project[6], char)
    draw_line(*z_project[5], *z_project[8], char)
    draw_line(*z_project[6], *z_project[7], char)
    draw_line(*z_project[7], *z_project[9], char)
    draw_line(*z_project[8], *z_project[9], char)    

    draw_line(*z_project[0], *z_project[10], char)
    draw_line(*z_project[1], *z_project[11], char)
    draw_line(*z_project[2], *z_project[12], char)
    draw_line(*z_project[3], *z_project[13], char)
    draw_line(*z_project[4], *z_project[14], char)
    draw_line(*z_project[5], *z_project[15], char)
    draw_line(*z_project[6], *z_project[16], char)
    draw_line(*z_project[7], *z_project[17], char)
    draw_line(*z_project[8], *z_project[18], char)
    draw_line(*z_project[9], *z_project[19], char)

    draw_line(*z_project[10], *z_project[11], char)
    draw_line(*z_project[10], *z_project[12], char)
    draw_line(*z_project[11], *z_project[14], char)
    draw_line(*z_project[12], *z_project[13], char)
    draw_line(*z_project[13], *z_project[15], char)
    draw_line(*z_project[14], *z_project[16], char)
    draw_line(*z_project[15], *z_project[18], char)
    draw_line(*z_project[16], *z_project[17], char)
    draw_line(*z_project[17], *z_project[19], char)
    draw_line(*z_project[18], *z_project[19], char)    
    draw_frame()

    end_timer()
