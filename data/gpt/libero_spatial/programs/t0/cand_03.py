def program(robot):
    objects = robot.objects()
    best = None
    for plate in objects:
        if plate.category != "plate":
            continue
        for ramekin in objects:
            if ramekin.category != "ramekin":
                continue
            dx = ramekin.pos[0] - plate.pos[0]
            dy = ramekin.pos[1] - plate.pos[1]
            length2 = dx * dx + dy * dy
            if length2 == 0:
                continue
            for bowl in objects:
                if bowl.category != "bowl" or "black" not in bowl.description.lower():
                    continue
                x = bowl.pos[0] - plate.pos[0]
                y = bowl.pos[1] - plate.pos[1]
                t = (x * dx + y * dy) / length2
                if 0 < t < 1:
                    score = (x - t * dx) ** 2 + (y - t * dy) ** 2
                    if best is None or score < best[0]:
                        best = (score, bowl, plate)
    if best is not None:
        robot.grasp(best[1])
        robot.place_on(best[2])
