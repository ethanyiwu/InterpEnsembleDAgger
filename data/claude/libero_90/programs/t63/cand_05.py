def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = max((o for o in objs if o not in bowls), key=lambda o: o.size[0] * o.size[1])
    robot.grasp(left)
    robot.place_on(right)
    try:
        robot.grasp(right)
        robot.place_on(tray)
    except Exception:
        robot.grasp(left)
        robot.place_on(tray)
        robot.grasp(right)
        robot.place_on(left)
