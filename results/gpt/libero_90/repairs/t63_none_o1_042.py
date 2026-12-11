def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos, tray_xy = tuple(left.pos), tuple(tray.pos[:2])
    stationary = [tuple(b.pos) for b in bowls[1:]
                  if b.description == right.description]

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    top = min((b for b in bowls if b.description == left.description),
              key=lambda b: math.dist(b.pos, left_pos))
    base = min((b for b in bowls if b is not top
                and b.description == right.description),
               key=lambda b: (any(math.dist(b.pos, pos) < 0.001
                                  for pos in stationary),
                              math.dist(b.pos[:2], tray_xy)))
    robot.grasp(top)
    robot.place_on(base)
