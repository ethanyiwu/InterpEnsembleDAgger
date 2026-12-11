def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    ax, ay = plate.pos[:2]
    vx = ramekin.pos[0] - ax
    vy = ramekin.pos[1] - ay
    length_sq = vx * vx + vy * vy

    def score(bowl):
        dx, dy = bowl.pos[0] - ax, bowl.pos[1] - ay
        t = (dx * vx + dy * vy) / length_sq if length_sq else 0
        t = max(0, min(1, t))
        return (dx - t * vx) ** 2 + (dy - t * vy) ** 2

    bowls = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    bowl = min(bowls, key=score)
    robot.grasp(bowl)
    robot.place_on(plate)
