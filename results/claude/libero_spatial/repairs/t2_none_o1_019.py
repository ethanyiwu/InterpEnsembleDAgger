def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    plates = [o for o in objs if o.category == "plate"]
    rams = [o for o in objs if o.category == "ramekin"]

    def between(b):
        for p in plates:
            for r in rams:
                mx, my = (p.pos[0] + r.pos[0]) / 2, (p.pos[1] + r.pos[1]) / 2
                if math.hypot(b.pos[0] - mx, b.pos[1] - my) < 0.05:
                    return True
        return False

    cx = sum(o.pos[0] for o in objs) / len(objs)
    cy = sum(o.pos[1] for o in objs) / len(objs)
    cands = [b for b in bowls if not between(b)] or bowls
    bowl = min(cands, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = plates[0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
