def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]

    robot.grasp(right)
    robot.place_on(tray)

    tx, ty, _ = tray.pos
    right = min((obj for obj in robot.objects() if obj.category == "bowl"),
                key=lambda obj: (obj.pos[0] - tx)**2 + (obj.pos[1] - ty)**2)
    robot.grasp(left)
    robot.place_on(right)
