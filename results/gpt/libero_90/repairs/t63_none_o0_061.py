def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    left_pos = tuple(bowls[-1].pos)
    other_positions = [tuple(obj.pos) for obj in bowls[1:-1]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    current = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(current, key=lambda obj: math.dist(obj.pos, left_pos))
    current.remove(left)
    for pos in other_positions:
        current.remove(min(current, key=lambda obj: math.dist(obj.pos, pos)))
    right, = current

    robot.grasp(left)
    robot.place_on(right)
