def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    candidates = [o for o in objs if "black bowl" in o.description.lower()] or \
                 [o for o in objs if "bowl" in o.description.lower()]

    def gap(o):
        dx = max(0.0, abs(o.pos[0] - plate.pos[0]) - (o.size[0] + plate.size[0]) / 2)
        dy = max(0.0, abs(o.pos[1] - plate.pos[1]) - (o.size[1] + plate.size[1]) / 2)
        return math.sqrt(dx * dx + dy * dy)

    bowl = sorted(candidates, key=gap)[0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
