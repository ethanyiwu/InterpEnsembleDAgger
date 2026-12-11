def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    px, py = plate.pos[:2]
    dx, dy = ramekin.pos[0] - px, ramekin.pos[1] - py
    length_sq = dx * dx + dy * dy

    def distance_sq(bowl):
        x, y = bowl.pos[0] - px, bowl.pos[1] - py
        t = max(0, min(1, (x * dx + y * dy) / (length_sq or 1)))
        return (x - t * dx) ** 2 + (y - t * dy) ** 2

    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=distance_sq,
    )
    robot.grasp(bowl)
    robot.place_on(plate)
