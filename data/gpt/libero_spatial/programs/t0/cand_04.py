def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    ramekin = next(o for o in objects if o.category == "ramekin")
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]

    def score(bowl):
        return sum(math.hypot(bowl.pos[0] - anchor.pos[0],
                              bowl.pos[1] - anchor.pos[1])
                   for anchor in (plate, ramekin))

    robot.grasp(min(bowls, key=score))
    robot.place_on(plate)
