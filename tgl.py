import time
import math

def init_display(x, y, char):
    print("\033[2J\033[H", end="", flush=True)

    global disp_x, disp_y, map_x, map_y, blank_frame, frame_map
    disp_x = 2*x
    disp_y = y

    map_x = x
    map_y = y

    blank_frame = (char * disp_x + "\n") * disp_y
    frame_map = []


def new_frame():
    frame_map[:] = blank_frame


def draw_frame():
    print("\033[H" + "".join(frame_map), end="")


def set_target_fps(fps_limit):
    global frame_time_limit, limit
    if fps_limit == 0:
        limit = False
    else:
        limit = True
        frame_time_limit = 1/fps_limit


def start_timer():
    global start
    start = time.perf_counter()


def end_timer():
    global frame_time
    if limit:
        real_frame_time = time.perf_counter() - start
        pause = frame_time_limit - real_frame_time
        if not pause <= 0:
            time.sleep(pause)

    end = time.perf_counter()
    frame_time = end - start


def get_frame_time():
    try:
        return frame_time
    except NameError:
        return time.perf_counter() - start


def get_fps():
    return "FPS : "+str(1/get_frame_time())


def draw_point(x, y, char):
    if x < 0 or y < 0:
        return
    if 2*x >= disp_x or y >= disp_y:
        return
    i = y * (disp_x + 2) + 2*x
    frame_map[i-y] = char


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


def draw_rectangle_outline(x, y, width, height, char):
    for col in range(width):
        draw_point(col+x, y, char)
        draw_point(col+x, height+y-1, char)    

    for row in range(height):
        draw_point(x, row+y, char)
        draw_point(width+x-1, row+y, char)


def draw_circle_outline(cx, cy, radius, char):
    x = radius
    y = 0
    decision = 1 - radius

    while x >= y:
        draw_point(cx + x, cy + y, char)
        draw_point(cx - x, cy + y, char)
        draw_point(cx + x, cy - y, char)
        draw_point(cx - x, cy - y, char)

        draw_point(cx + y, cy + x, char)
        draw_point(cx - y, cy + x, char)
        draw_point(cx + y, cy - x, char)
        draw_point(cx - y, cy - x, char)

        y += 1

        if decision < 0:
            decision += 2 * y + 1
        else:
            x -= 1
            decision += 2 * (y - x) + 1


def draw_circle(cx, cy, radius, char):
    x = radius
    y = 0
    decision = 1 - radius

    while x >= y:
        for i in range(-x, x + 1):
            draw_point(cx + i, cy + y, char)
            draw_point(cx + i, cy - y, char)

        for i in range(-y, y + 1):
            draw_point(cx + i, cy + x, char)
            draw_point(cx + i, cy - x, char)
        
        y += 1

        if decision < 0:
            decision += 2 * y + 1
        else:
            x -= 1
            decision += 2 * (y - x) + 1


def draw_triangle_outline(x1, y1, x2, y2, x3, y3, char):
    draw_line(x1, y1, x2, y2, char)
    draw_line(x2, y2, x3, y3, char)
    draw_line(x3, y3, x1, y1, char)


def draw_triangle(x1, y1, x2, y2, x3, y3, char):
    vertices = sorted([(x1, y1), (x2, y2), (x3, y3)],
                      key=lambda p: p[1])

    x1, y1 = vertices[0]
    x2, y2 = vertices[1]
    x3, y3 = vertices[2]

    def edge_x(xa, ya, xb, yb, y):
        dy = yb - ya

        if dy == 0:
            return xa

        return xa + (xb - xa) * (y - ya) // dy

    for y in range(y1, y3 + 1):
        intersections = []

        if y1 <= y <= y2:
            intersections.append(edge_x(x1, y1, x2, y2, y))

        if y2 <= y <= y3:
            intersections.append(edge_x(x2, y2, x3, y3, y))

        if y1 <= y <= y3:
            intersections.append(edge_x(x1, y1, x3, y3, y))

        if len(intersections) < 2:
            continue

        left = min(intersections)
        right = max(intersections)

        for x in range(left, right + 1):
            draw_point(x, y, char)


class Vector3():
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
        
    def copy(self):
        return Vector3(self.x, self.y, self.z)


def project(Vector3_, focal_lenght):
    if Vector3_.z <= 0:
        return
    
    x = map_x // 2 + focal_lenght * Vector3_.x / Vector3_.z
    y = map_y // 2 - focal_lenght * Vector3_.y / Vector3_.z

    margin = 2
    if x < margin * -map_x or x > (margin + 1) * map_x:
        return
    if y < margin * -map_y or y > (margin + 1) * map_y:
        return
    
    return int(x), int(y)


def rotate_x(Vector3_, angle):
    x = Vector3_.x
    y = Vector3_.y
    z = Vector3_.z

    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    return Vector3(
        x,
        y * cos_a - z * sin_a,
        z * cos_a + y * sin_a
    )


def rotate_y(Vector3_, angle):
    x = Vector3_.x
    y = Vector3_.y
    z = Vector3_.z

    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    return Vector3(
        x * cos_a - y * sin_a,
        y,
        z * cos_a + y * sin_a,
    )


def rotate_z(Vector3_, angle):
    x = Vector3_.x
    y = Vector3_.y
    z = Vector3_.z

    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    return Vector3(
        x * cos_a - y * sin_a,
        y * cos_a + x * sin_a,
        z
    )
