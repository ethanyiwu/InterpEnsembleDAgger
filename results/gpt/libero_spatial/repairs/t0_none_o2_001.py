def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"
             and "black" in o.description.lower()]
    plates = [o for o in objects if o.category == "plate"]
    ramekins = [o for o in objects if o.category == "ramekin"]
    if not (bowls and plates and ramekins):
        return

    best = None
    for plate in plates:
        px, py, _ = plate.pos
        for ramekin in ramekins:
            dx, dy = ramekin.pos[0] - px, ramekin.pos[1] - py
            length2 = dx * dx + dy * dy
            if not length2:
                continue
            for bowl in bowls:
                bx, by = bowl.pos[0] - px, bowl.pos[1] - py
                t = (bx * dx + by * dy) / length2
                if 0 < t < 1:
                    offset = math.hypot(bx - t * dx, by - t * dy)
                    if offset <= max(bowl.size[:2]) and (
                        best is None or offset < best[0]
                    ):
                        best = (offset, bowl, plate)

    if best is None:
        grip = robot.gripper_pos()
        bowl = min(bowls, key=lambda o: math.dist(o.pos[:2], grip[:2]))
        plate = min(plates, key=lambda o: math.dist(o.pos[:2], bowl.pos[:2]))
    else:
        _, bowl, plate = best

    robot.grasp(bowl)
    robot.place_on(plate)
