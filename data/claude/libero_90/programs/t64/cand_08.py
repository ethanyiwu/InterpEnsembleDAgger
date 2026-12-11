def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description.lower()]
    right = min(bowls, key=lambda o: o.pos[1])
    left = max(bowls, key=lambda o: o.pos[1])
    others = [o for o in objs if o not in bowls]
    trays = [o for o in others if "tray" in o.description.lower() or o.category == "tray"]
    tray = trays[0] if trays else max(others, key=lambda o: o.size[0] * o.size[1])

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
