def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    objs = robot.objects()
    tray = next(o for o in objs if o.category == "tray")
    bowls = [o for o in objs if o.category == "bowl"]
    if len(bowls) < 2:
        if bowls:
            pick(bowls[0])
            robot.place_on(tray)
        return
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]

    pick(left)
    robot.place_on(tray)

    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    right2 = min(bowls, key=lambda o: d(o, right))
    others = [o for o in bowls if o is not right2]
    left2 = min(others, key=lambda o: d(o, tray)) if others else left

    pick(right2)
    robot.place_on(left2)
