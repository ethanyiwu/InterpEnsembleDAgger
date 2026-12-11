def program(robot):
    objects = robot.objects()
    bowls = sorted(
        [obj for obj in objects if "bowl" in obj.description.lower()],
        key=lambda obj: obj.pos[1]
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if "tray" in obj.description.lower())
    robot.grasp(left)
    robot.place_on(tray)
    robot.grasp(right)
    robot.place_on(left)
