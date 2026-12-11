def program(robot):
    objs = robot.objects()
    plate = max((o for o in objs if "plate" in o.description.lower()),
                key=lambda o: o.size[0] * o.size[1])
    bowls = [o for o in objs if "bowl" in o.description.lower()]
    black = [o for o in bowls if "black" in o.description.lower()]
    candidates = black or bowls

    def edge_gap(o):
        gx = abs(o.pos[0] - plate.pos[0]) - (o.size[0] + plate.size[0]) / 2
        gy = abs(o.pos[1] - plate.pos[1]) - (o.size[1] + plate.size[1]) / 2
        return math.hypot(max(gx, 0.0), max(gy, 0.0)) + 0.01 * math.hypot(
            o.pos[0] - plate.pos[0], o.pos[1] - plate.pos[1])

    bowl = min(candidates, key=edge_gap)
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(plate)
