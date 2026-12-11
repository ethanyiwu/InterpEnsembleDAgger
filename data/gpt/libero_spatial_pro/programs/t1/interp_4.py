def program(robot):
    objects = robot.objects()
    ramekin = next(o for o in objects
                   if "ramekin" in (o.category + " " + o.description).lower())
    plate = next(o for o in objects if o.category.lower() == "plate")
    vessels = ("bowl", "ramekin", "cup", "mug", "crock", "pot", "vessel")
    candidates = [
        o for o in objects
        if o is not ramekin and "black" in o.description.lower()
        and any(v in (o.category + " " + o.description).lower() for v in vessels)
    ]
    bowl = min(candidates, key=lambda o:
               (o.pos[0] - ramekin.pos[0]) ** 2
               + (o.pos[1] - ramekin.pos[1]) ** 2)
    robot.grasp(bowl)
    robot.place_on(plate)
