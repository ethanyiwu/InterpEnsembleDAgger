def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    px, py = plate.pos[:2]
    vx, vy = ramekin.pos[0] - px, ramekin.pos[1] - py
    length_sq = vx * vx + vy * vy

    candidates = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower()
        and 0 <= (o.pos[0] - px) * vx + (o.pos[1] - py) * vy <= length_sq
    ]
    bowl = min(
        candidates,
        key=lambda o: ((o.pos[0] - px) * vy - (o.pos[1] - py) * vx) ** 2
    )
    robot.grasp(bowl)
    robot.place_on(plate)
