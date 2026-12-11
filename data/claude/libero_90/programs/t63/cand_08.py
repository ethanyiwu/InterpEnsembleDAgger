def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description]
    left = max(bowls, key=lambda o: o.pos[1])
    right = next(o for o in bowls if o is not left)
    tray = next(o for o in objs if "tray" in o.description)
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
