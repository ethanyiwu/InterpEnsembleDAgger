def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = tuple(left.pos)
    x, y = tray.pos[:2]
    dx, dy = tray.size[:2]
    stationary = [tuple(b.pos) for b in bowls[1:]
                  if b.description == right.description]

    def locate_bowls():
        current = [b for b in robot.objects() if b.category == "bowl"]
        top = min((b for b in current if b.description == left.description),
                  key=lambda b: math.dist(b.pos, left_pos))
        base = min((b for b in current
                    if b is not top and b.description == right.description),
                   key=lambda b: (any(math.dist(b.pos, p) < 0.001
                                      for p in stationary),
                                  math.dist(b.pos[:2], (x, y))))
        return top, base

    def in_tray(bowl):
        return (abs(bowl.pos[0] - x) <= dx / 2
                and abs(bowl.pos[1] - y) <= dy / 2)

    robot.grasp(right)
    robot.place_on(tray)
    top, base = locate_bowls()
    if not in_tray(base):
        robot.grasp(base)
        robot.place_at(x, y)
        top, base = locate_bowls()

    robot.grasp(top)
    if in_tray(base):
        robot.place_on(base)
    else:
        robot.place_at(x, y)
