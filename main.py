
def set_disp_size(size_x:int, size_y:int):
    print("\033[2J\033[H", end="", flush=True)

    global disp_x, disp_y, blank_frame, frame_map
    disp_x = size_x
    disp_y = size_y

    blank_frame = ("." * disp_x + "\n") * disp_y
    frame_map = []


def new_frame():
    global frame_map
    frame_map[:] = blank_frame


def draw_frame():
    print("\033[H" + "".join(frame_map), end="")


def draw_point(pos_x:int, pos_y:int):
    if pos_x < 0 or pos_y < 0:
        return
    if pos_x >= disp_x or pos_y >= disp_y:
        return
    i = pos_y * (disp_x + 1) + pos_x
    frame_map[i] = "@"


def draw_line(pos0_x, pos0_y, pos1_x, pos1_y):
    pass


set_disp_size(80, 22)

new_frame()

draw_point(0, 0)
draw_point(79, 21)

draw_frame()
