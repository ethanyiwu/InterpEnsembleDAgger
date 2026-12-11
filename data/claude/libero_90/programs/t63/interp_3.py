def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl"]
    tray = next(o for o in robot.objects() if o.category == "tray")
    left = max(bowls, key=lambda b: b.pos[1])
    right = min(bowls, key=lambda b: b.pos[1])
    robot.grasp(right)
    robot.place_on(tray)
    robot.grasp(left)
    robot.place_on(right)
