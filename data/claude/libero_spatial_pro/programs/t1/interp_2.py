def program(robot):
    objs = robot.objects()
    ramekin = next(o for o in objs if o.category == "ramekin")
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]

    def gap(a, b):
        gx = max(0.0, abs(a.pos[0] - b.pos[0]) - (a.size[0] + b.size[0]) / 2)
        gy = max(0.0, abs(a.pos[1] - b.pos[1]) - (a.size[1] + b.size[1]) / 2)
        return math.hypot(gx, gy)

    bowl = min(bowls, key=lambda b: gap(b, ramekin))
    robot.grasp(bowl)
    robot.place_on(plate)
