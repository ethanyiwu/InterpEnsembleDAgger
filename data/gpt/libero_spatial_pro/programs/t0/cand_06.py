def program(robot):
    objects = robot.objects()
    best = None
    for plate in objects:
        if plate.category != "plate":
            continue
        for ramekin in objects:
            if ramekin.category != "ramekin":
                continue
            span = math.hypot(plate.pos[0] - ramekin.pos[0],
                              plate.pos[1] - ramekin.pos[1])
            if span == 0:
                continue
            for bowl in objects:
                if bowl.category != "bowl" or "black" not in bowl.description.lower():
                    continue
                a = math.hypot(bowl.pos[0] - plate.pos[0],
                               bowl.pos[1] - plate.pos[1])
                b = math.hypot(bowl.pos[0] - ramekin.pos[0],
                               bowl.pos[1] - ramekin.pos[1])
                if a < span and b < span:
                    score = (a + b) / span
                    if best is None or score < best[0]:
                        best = (score, bowl, plate)
    if best is not None:
        robot.grasp(best[1])
        robot.place_on(best[2])
