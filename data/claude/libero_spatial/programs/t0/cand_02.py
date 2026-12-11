def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description] or \
            [o for o in objs if o.category == "bowl"]

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    bowl = min(bowls, key=lambda b: d(b, plate) + d(b, ramekin))
    robot.grasp(bowl)
    robot.place_on(plate)
