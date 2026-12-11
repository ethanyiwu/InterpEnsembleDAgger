def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl" and "black" in o.description.lower()]
    best = None
    for plate in objects:
        if plate.category != "plate":
            continue
        for ramekin in objects:
            if ramekin.category != "ramekin":
                continue
            distance = math.hypot(plate.pos[0] - ramekin.pos[0],
                                  plate.pos[1] - ramekin.pos[1])
            for bowl in bowls:
                a = math.hypot(bowl.pos[0] - plate.pos[0],
                               bowl.pos[1] - plate.pos[1])
                b = math.hypot(bowl.pos[0] - ramekin.pos[0],
                               bowl.pos[1] - ramekin.pos[1])
                if max(a, b) < distance:
                    score = a + b - distance
                    if best is None or score < best[0]:
                        best = (score, bowl, plate)
    if best is not None:
        robot.grasp(best[1])
        robot.place_on(best[2])
