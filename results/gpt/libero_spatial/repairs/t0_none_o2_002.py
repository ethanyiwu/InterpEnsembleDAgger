def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"
             and "black" in o.description.lower()]
    plates = [o for o in objects if o.category == "plate"]
    ramekins = [o for o in objects if o.category == "ramekin"]

    best = None
    for plate in plates:
        px, py, _ = plate.pos
        for ramekin in ramekins:
            dx, dy = ramekin.pos[0] - px, ramekin.pos[1] - py
            length2 = dx * dx + dy * dy
            for bowl in bowls:
                bx, by = bowl.pos[0] - px, bowl.pos[1] - py
                t = (bx * dx + by * dy) / length2 if length2 else 0
                u = max(0, min(1, t))
                distance = math.hypot(bx - u * dx, by - u * dy)
                score = (not (0 < t < 1 and distance <= max(bowl.size[:2])),
                         distance)
                if best is None or score < best[0]:
                    best = (score, bowl, plate)

    if best is not None:
        _, bowl, plate = best
        robot.grasp(bowl)
        robot.place_on(plate)
