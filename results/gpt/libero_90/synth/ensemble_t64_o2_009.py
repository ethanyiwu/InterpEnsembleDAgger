def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    base, top = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(top)
    robot.place_on(base)
    robot.grasp(base)
    robot.place_on(tray)
