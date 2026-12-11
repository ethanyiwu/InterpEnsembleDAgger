def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    px, py = plate.pos[:2]
    vx, vy = ramekin.pos[0] - px, ramekin.pos[1] - py
    length_sq = vx * vx + vy * vy

    def score(bowl):
        x, y = bowl.pos[0] - px, bowl.pos[1] - py
        t = max(0, min(1, (x * vx + y * vy) / (length_sq or 1)))
        return ((x - t * vx) ** 2 + (y - t * vy) ** 2, abs(t - 0.5))

    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=score,
    )
    robot.grasp(bowl)
    robot.place_on(plate)
