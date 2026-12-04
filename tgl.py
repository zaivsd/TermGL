
def set_disp_size(x:int, y:int):
    print("\033[2J\033[H", end="", flush=True)

    global disp_x, disp_y, blank_frame, frame_map
    disp_x = x
    disp_y = y

    blank_frame = (" " * disp_x + "\n") * disp_y
    frame_map = []


def new_frame():
    global frame_map
    frame_map[:] = blank_frame


def draw_frame():
    print("\033[H" + "".join(frame_map), end="")


def draw_point(x:int, y:int, char:str):
    if x < 0 or y < 0:
        return
    if x >= disp_x or y >= disp_y:
        return
    i = y * (disp_x + 1) + x
    frame_map[i] = char


def draw_line(x0, y0, x1, y1, char):
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)

    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1

    error = dx - dy

    while True:
        draw_point(x0, y0, char)

        if x0 == x1 and y0 == y1:
            break

        e2 = 2 * error

        if e2 > -dy:
            error -= dy
            x0 += sx

        if e2 < dx:
            error += dx
            y0 += sy


set_disp_size(80, 22)

new_frame()

draw_point(0, 0, "@")
draw_point(79, 21, "@")
draw_line(50,10, 20,15, "@")

draw_frame()
