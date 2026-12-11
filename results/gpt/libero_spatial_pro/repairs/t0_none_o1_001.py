def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects
             if obj.category == "bowl" and "black" in obj.description.lower()]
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
            for bowl in bowls:
                bx, by = bowl.pos[0] - px, bowl.pos[1] - py
                t = (bx * dx + by * dy) / length2
                t = max(0, min(1, t))
                score = (bx - t * dx) ** 2 + (by - t * dy) ** 2
                if best is None or score < best[0]:
                    best = (score, bowl, plate)
    if best is not None:
        _, bowl, plate = best
        robot.grasp(bowl)
        robot.place_on(plate)
