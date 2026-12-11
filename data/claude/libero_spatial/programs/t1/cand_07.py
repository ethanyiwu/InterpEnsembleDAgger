def program(robot):
    objs = robot.objects()
    ramekin = next(o for o in objs if "ramekin" in o.description.lower())
    plate = next(o for o in objs if "plate" in o.description.lower())
    cands = [o for o in objs if "black bowl" in o.description.lower()] or \
            [o for o in objs if "bowl" in o.description.lower()]

    def gap(o):
        # edge-to-edge gap between footprints, falling back to center distance as tiebreak
        gx = max(0.0, abs(o.pos[0] - ramekin.pos[0]) - (o.size[0] + ramekin.size[0]) / 2)
        gy = max(0.0, abs(o.pos[1] - ramekin.pos[1]) - (o.size[1] + ramekin.size[1]) / 2)
        return (math.hypot(gx, gy),
                (o.pos[0] - ramekin.pos[0]) ** 2 + (o.pos[1] - ramekin.pos[1]) ** 2)

    bowl = sorted(cands, key=gap)[0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(plate)
