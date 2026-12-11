def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = tuple(left.pos)
    left_name, right_name = left.description, right.description
    tray_xy = tuple(tray.pos[:2])
    stationary = {tuple(b.pos) for b in bowls[1:] if b.description == right_name}

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min((b for b in bowls if b.description == left_name),
               key=lambda b: math.dist(b.pos, left_pos))
    right = min((b for b in bowls if b is not left and b.description == right_name),
                key=lambda b: (tuple(b.pos) in stationary,
                               math.dist(b.pos[:2], tray_xy)))
    robot.grasp(left)
    robot.place_on(right)
