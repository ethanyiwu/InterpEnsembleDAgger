def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    x, y, z = tray.pos
    dx, dy, dz = tray.size
    other_positions = {tuple(bowl.pos) for bowl in bowls[:-1]}

    def find_left():
        return min((obj for obj in robot.objects()
                    if obj.category == "bowl" and tuple(obj.pos) not in other_positions),
                   key=lambda obj: (obj.pos[0] - x) ** 2 + (obj.pos[1] - y) ** 2)

    robot.grasp(left)
    robot.place_on(tray)
    left = find_left()

    lx, ly, lz = left.pos
    if (abs(lx - x) >= dx / 2 or abs(ly - y) >= dy / 2
            or lz - left.size[2] / 2 >= z + dz / 2):
        robot.grasp(left)
        robot.place_at(x, y)
        left = find_left()

    robot.grasp(right)
    robot.place_on(left)
