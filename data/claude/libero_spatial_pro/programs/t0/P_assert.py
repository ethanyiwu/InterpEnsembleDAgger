def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    ramekins = [o for o in objs if o.category == "ramekin"]
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    assert len(plates) == 1, "expected exactly one plate"
    assert len(ramekins) == 1, "expected exactly one ramekin"
    assert len(bowls) >= 1, "expected at least one black bowl"
    plate, ramekin = plates[0], ramekins[0]

    px, py = plate.pos[0], plate.pos[1]
    vx, vy = ramekin.pos[0] - px, ramekin.pos[1] - py
    L = math.hypot(vx, vy)
    assert L > 1e-6, "plate and ramekin coincide"

    def between_metrics(b):
        dx, dy = b.pos[0] - px, b.pos[1] - py
        t = (dx * vx + dy * vy) / (L * L)
        perp = abs(dx * vy - dy * vx) / L
        return t, perp

    between = []
    for b in bowls:
        t, perp = between_metrics(b)
        if 0.0 < t < 1.0 and perp < 0.06:
            between.append(b)
    assert len(between) == 1, "expected exactly one black bowl between the plate and the ramekin"
    target = between[0]

    robot.grasp(target)
    robot.place_on(plate)
