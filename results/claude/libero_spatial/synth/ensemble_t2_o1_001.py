def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    others = [o for o in objs if o.category != "bowl"]
    plate = next(o for o in objs if o.category == "plate")

    def isolation(b):
        ds = [math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1]) for o in others]
        return min(ds) if ds else 0.0

    bowl = max(bowls, key=isolation)
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
