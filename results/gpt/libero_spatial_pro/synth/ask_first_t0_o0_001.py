def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    px, py = plate.pos[:2]
    dx, dy = ramekin.pos[0] - px, ramekin.pos[1] - py
    length_sq = dx * dx + dy * dy

    def score(bowl):
        x, y = bowl.pos[0] - px, bowl.pos[1] - py
        t = (x * dx + y * dy) / length_sq if length_sq else 0
        t = max(0, min(1, t))
        return (x - t * dx) ** 2 + (y - t * dy) ** 2, abs(t - 0.5)

    bowl = min(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=score,
    )
    robot.grasp(bowl)
    robot.place_on(plate)
