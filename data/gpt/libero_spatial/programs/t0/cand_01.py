def program(robot):
    objects = robot.objects()
    best = None
    best_score = float("inf")
    for plate in objects:
        if plate.category != "plate":
            continue
        for ramekin in objects:
            if ramekin.category != "ramekin":
                continue
            vx = ramekin.pos[0] - plate.pos[0]
            vy = ramekin.pos[1] - plate.pos[1]
            length2 = vx * vx + vy * vy
            if not length2:
                continue
            for bowl in objects:
                if bowl.category != "bowl" or "black" not in bowl.description.lower():
                    continue
                dx = bowl.pos[0] - plate.pos[0]
                dy = bowl.pos[1] - plate.pos[1]
                t = max(0, min(1, (dx * vx + dy * vy) / length2))
                score = (dx - t * vx) ** 2 + (dy - t * vy) ** 2
                if score < best_score:
                    best_score = score
                    best = bowl, plate
    if best is not None:
        robot.grasp(best[0])
        robot.place_on(best[1])
