def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = (plate.size[1] + dy) / 2
    offsets = [gap + d for d in (0.003, 0.004, 0.006, 0.01, 0.012, 0.015, 0.02, 0.03, 0.04, 0.06, 0.09)]
    offsets += [max(d, gap + 0.02) for d in (0.16, 0.17, 0.18, 0.20)]
    preferred = max(0.18, gap + 0.02)
    offsets.sort(key=lambda offset: abs(offset - preferred))
    obstacles = [(o, 0.002 if o is plate else 0.005) for o in objects if o is not pudding]

    for tx in (x, x - 0.04, x + 0.04):
        for offset in offsets:
            ty = y - offset
            if all(
                abs(o.pos[0] - tx) >= (o.size[0] + dx) / 2 + clearance
                or abs(o.pos[1] - ty) >= (o.size[1] + dy) / 2 + clearance
                for o, clearance in obstacles
            ):
                robot.grasp(pudding)
                robot.place_at(tx, ty)
                return
