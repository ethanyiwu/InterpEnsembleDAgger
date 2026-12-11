def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if "plate" in o.description.lower())

    def gap(a, b):
        dx = max(0.0, abs(a.pos[0] - b.pos[0]) - (a.size[0] + b.size[0]) / 2)
        dy = max(0.0, abs(a.pos[1] - b.pos[1]) - (a.size[1] + b.size[1]) / 2)
        return math.hypot(dx, dy)

    candidates = [o for o in objs if "bowl" in o.description.lower() and o is not plate]
    black = [o for o in candidates if "black" in o.description.lower()]
    bowl = min(black or candidates, key=lambda o: gap(o, plate))

    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
