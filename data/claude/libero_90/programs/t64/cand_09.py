def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description.lower()]
    right = min(bowls, key=lambda o: o.pos[1])
    left = max(bowls, key=lambda o: o.pos[1])
    trays = [o for o in objs if "tray" in o.description.lower()]
    tray = trays[0] if trays else max(objs, key=lambda o: o.size[0] * o.size[1])

    def attempt(action, target, tries=3):
        for i in range(tries):
            try:
                action(target)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    attempt(robot.grasp, right)
    robot.place_on(left)
    attempt(robot.grasp, left)
    robot.place_on(tray)
