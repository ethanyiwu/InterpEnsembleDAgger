def program(robot):
    objects = robot.objects()
    best = None

    def distance(a, b):
        return sum((a.pos[i] - b.pos[i]) ** 2 for i in (0, 1)) ** 0.5

    for bowl in objects:
        if bowl.category != "bowl" or "black" not in bowl.description.lower():
            continue
        for plate in objects:
            if plate.category != "plate":
                continue
            for ramekin in objects:
                if ramekin.category != "ramekin":
                    continue
                span = distance(plate, ramekin)
                if span == 0:
                    continue
                a, b = distance(bowl, plate), distance(bowl, ramekin)
                if max(a, b) < span:
                    score = (a + b) / span
                    if best is None or score < best[0]:
                        best = (score, bowl, plate)

    if best is not None:
        robot.grasp(best[1])
        robot.place_on(best[2])
