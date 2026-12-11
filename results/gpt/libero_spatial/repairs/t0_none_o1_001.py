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
            dx = ramekin.pos[0] - px
            dy = ramekin.pos[1] - py
            length2 = dx * dx + dy * dy
            if not length2:
                continue
            for bowl in objects:
                if bowl.category != "bowl" or "black" not in bowl.description.lower():
                    continue
                bx, by = bowl.pos[0] - px, bowl.pos[1] - py
                t = max(0, min(1, (bx * dx + by * dy) / length2))
                score = (bx - t * dx) ** 2 + (by - t * dy) ** 2
                if best is None or score < best[0]:
                    best = (score, bowl, plate)
    if best is not None:
        _, bowl, plate = best
        robot.grasp(bowl)
        robot.place_on(plate)
