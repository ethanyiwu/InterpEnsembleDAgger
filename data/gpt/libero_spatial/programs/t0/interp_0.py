def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    px, py = plate.pos[:2]
    rx, ry = ramekin.pos[:2]
    dx, dy = rx - px, ry - py
    mx, my = (px + rx) / 2, (py + ry) / 2
    candidates = [
        o for o in objects
        if o.category == "bowl" and "black" in o.description.lower()
        and 0 <= (o.pos[0] - px) * dx + (o.pos[1] - py) * dy <= dx * dx + dy * dy
    ]
    bowl = min(candidates, key=lambda o: (o.pos[0] - mx) ** 2 + (o.pos[1] - my) ** 2)
    robot.grasp(bowl)
    robot.place_on(plate)
