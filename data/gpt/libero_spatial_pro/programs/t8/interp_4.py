def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    bowls = [
        o for o in objects
        if "black" in o.description.lower()
        and any(name in (o.category + " " + o.description).lower()
                for name in ("bowl", "ramekin"))
    ]
    bowl = min(bowls, key=lambda o:
               (o.pos[0] - plate.pos[0]) ** 2
               + (o.pos[1] - plate.pos[1]) ** 2)
    robot.grasp(bowl)
    robot.place_on(plate)
