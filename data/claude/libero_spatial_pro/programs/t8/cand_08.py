def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    bowls = [o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()] \
        or [o for o in objs if o.category == "bowl"]

    def footprint_gap(o):
        gx = max(0.0, abs(o.pos[0] - plate.pos[0]) - (o.size[0] + plate.size[0]) / 2)
        gy = max(0.0, abs(o.pos[1] - plate.pos[1]) - (o.size[1] + plate.size[1]) / 2)
        center = (o.pos[0] - plate.pos[0]) ** 2 + (o.pos[1] - plate.pos[1]) ** 2
        return (math.hypot(gx, gy), center)

    bowl = sorted(bowls, key=footprint_gap)[0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
