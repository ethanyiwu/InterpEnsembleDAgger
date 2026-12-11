def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description.lower() or o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = max((o for o in objs if "tray" in o.description.lower() or o.category == "tray"),
               key=lambda o: o.size[0] * o.size[1])

    def attempt(action, *args):
        for i in range(4):
            try:
                return action(*args)
            except PrimitiveError:
                if i == 3:
                    raise

    attempt(robot.grasp, right)
    attempt(robot.place_on, left)
    attempt(robot.grasp, left)
    attempt(robot.place_on, tray)
