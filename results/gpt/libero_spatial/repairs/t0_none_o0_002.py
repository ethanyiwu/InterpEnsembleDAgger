def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    best = None
    for plate in (o for o in objects if o.category == "plate"):
        px, py, _ = plate.pos
        for ramekin in (o for o in objects if o.category == "ramekin"):
            dx, dy = ramekin.pos[0] - px, ramekin.pos[1] - py
            length2 = dx * dx + dy * dy
            if not length2:
                continue
            for bowl in bowls:
                bx, by = bowl.pos[0] - px, bowl.pos[1] - py
                t = (bx * dx + by * dy) / length2
                u = max(0, min(1, t))
                distance2 = (bx - u * dx) ** 2 + (by - u * dy) ** 2
                width = (max(bowl.size[:2]) + (1 - u) * max(plate.size[:2])
                         + u * max(ramekin.size[:2])) / 2
                score = (not (0 < t < 1 and distance2 <= width ** 2), distance2)
                if best is None or score < best[0]:
                    best = (score, bowl, plate)
    if best is not None:
        robot.grasp(best[1])
        robot.place_on(best[2])
