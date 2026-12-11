def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    px, py = plate.pos[:2]
    vx, vy = ramekin.pos[0] - px, ramekin.pos[1] - py
    length_sq = vx * vx + vy * vy

    def distance_sq(bowl):
        dx, dy = bowl.pos[0] - px, bowl.pos[1] - py
        t = max(0, min(1, (dx * vx + dy * vy) / (length_sq or 1)))
        return (dx - t * vx) ** 2 + (dy - t * vy) ** 2

    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=distance_sq,
    )
    robot.grasp(bowl)
    robot.place_on(plate)
