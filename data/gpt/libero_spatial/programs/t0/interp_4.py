def program(robot):
    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: o.description.lower() != "plate")
    ramekin = min((o for o in objects if o.category == "ramekin"),
                  key=lambda o: o.description.lower() != "ramekin")
    ax, ay = plate.pos[:2]
    bx, by = ramekin.pos[:2]
    vx, vy = bx - ax, by - ay
    length2 = vx * vx + vy * vy
    candidates = []
    for o in objects:
        d = o.description.lower()
        if o is plate or o is ramekin or "black" not in d:
            continue
        if o.category not in ("bowl", "ramekin") and not any(
            word in d for word in ("bowl", "ramekin")
        ):
            continue
        x, y = o.pos[:2]
        if 0 <= (x - ax) * vx + (y - ay) * vy <= length2:
            candidates.append(o)
    bowl = min(candidates, key=lambda o:
               (o.pos[0] - (ax + bx) / 2) ** 2 +
               (o.pos[1] - (ay + by) / 2) ** 2)
    robot.grasp(bowl)
    robot.place_on(plate)
