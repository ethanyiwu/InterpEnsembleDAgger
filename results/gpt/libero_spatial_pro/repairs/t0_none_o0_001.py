def program(robot):
    objects = robot.objects()
    best = None
    for plate in objects:
        if plate.category != "plate":
            continue
        px, py, _ = plate.pos
        for ramekin in objects:
            if ramekin.category != "ramekin":
                continue
            dx, dy = ramekin.pos[0] - px, ramekin.pos[1] - py
            length2 = dx * dx + dy * dy
            if not length2:
                continue
            for bowl in objects:
                if bowl.category != "bowl" or "black" not in bowl.description.lower():
                    continue
                bx, by = bowl.pos[0] - px, bowl.pos[1] - py
                t = (bx * dx + by * dy) / length2
                nearest = max(0, min(1, t))
                score = ((bx - nearest * dx) ** 2 + (by - nearest * dy) ** 2,
                         not 0 < t < 1)
                if best is None or score < best[0]:
                    best = (score, bowl, plate)
    if best is not None:
        robot.grasp(best[1])
        robot.place_on(best[2])
