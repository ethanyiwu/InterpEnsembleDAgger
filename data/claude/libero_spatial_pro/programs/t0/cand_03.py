def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description] or \
            [o for o in objs if o.category == "bowl"]

    mx = (plate.pos[0] + ramekin.pos[0]) / 2
    my = (plate.pos[1] + ramekin.pos[1]) / 2
    bowl = min(bowls, key=lambda b: math.hypot(b.pos[0] - mx, b.pos[1] - my))

    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
