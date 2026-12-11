def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    top = max(bowls, key=lambda obj: obj.pos[1])
    bottom = min(bowls, key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(top)
    robot.place_on(bottom)
    robot.grasp(bottom)
    robot.place_on(tray)
