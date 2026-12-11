def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description]
    right = min(bowls, key=lambda o: o.pos[1])
    left = max(bowls, key=lambda o: o.pos[1])
    tray = max((o for o in objs if "tray" in o.description or o.category == "tray"),
               key=lambda o: o.size[0] * o.size[1])

    def pick(obj, tries=4):
        for i in range(tries):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    pick(right)
    robot.place_on(left)
    pick(left)
    robot.place_on(tray)
