def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description.lower()]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    others = [o for o in objs if o not in bowls]
    tray = max(others, key=lambda o: ("tray" in o.description.lower(), o.size[0] * o.size[1]))

    def attempt(action, target, tries=4):
        for i in range(tries):
            try:
                return action(target)
            except PrimitiveError:
                if i == tries - 1:
                    raise

    attempt(robot.grasp, right)
    robot.place_on(left)
    attempt(robot.grasp, left)
    robot.place_on(tray)
