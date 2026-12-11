def program(robot):
    objs = robot.objects()
    ramekin = next(o for o in objs if o.category == "ramekin")
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    if not bowls:
        bowls = [o for o in objs if o.category == "bowl"]
    rx, ry = ramekin.pos[0], ramekin.pos[1]
    aligned = [b for b in bowls if abs(b.pos[0] - rx) < 0.1] or bowls
    bowl = min(aligned, key=lambda b: abs(b.pos[1] - ry) + 2 * abs(b.pos[0] - rx))
    robot.grasp(bowl)
    robot.place_on(plate)
