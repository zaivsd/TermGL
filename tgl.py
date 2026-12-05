
def set_disp_size(x, y):
    print("\033[2J\033[H", end="", flush=True)

    global disp_x, disp_y, blank_frame, frame_map
    disp_x = x
    disp_y = y

    blank_frame = (" " * disp_x + "\n") * disp_y
    frame_map = []


def new_frame():
    frame_map[:] = blank_frame


def draw_frame():
    print("\033[H" + "".join(frame_map), end="")


def draw_point(x, y, char):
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


def draw_rectangle(x, y, width, height, char):
    for row in range(height):
        for col in range(width):
            draw_point(col+x, row+y, char)


def draw_rec_outline(x, y, width, height, char):
    if width == 0 or height == 0:
        return

    for col in range(width):
        draw_point(col+x, y, char)

    for row in range(height):
        draw_point(x, row+y, char)

    for row in range(height):
        draw_point(width+x-1, row+y, char)

    for col in range(width):
        draw_point(col+x, height+y-1, char)    

