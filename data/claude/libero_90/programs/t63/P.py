def program(robot):
    objs = robot.objects()
    bowls = sorted([o for o in objs if o.category == "bowl"], key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objs if o.category == "tray")
    robot.grasp(left)
    robot.place_on(right)
    try:
        robot.grasp(right)
    except Exception:
        robot.grasp(left)
        robot.place_on(tray)
        robot.grasp(right)
        robot.place_on(left)
        return
    robot.place_on(tray)
