def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    min_z = min(o.pos[2] for o in bowls)
    bowls = [o for o in bowls if o.pos[2] < min_z + 0.01] or bowls

    def clearance(b):
        others = [o for o in objs if o is not b]
        if not others:
            return 0.0
        return min(math.hypot(o.pos[0] - b.pos[0], o.pos[1] - b.pos[1]) for o in others)

    bowl = max(bowls, key=clearance)
    plate = next(o for o in objs if o.category == "plate")
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
