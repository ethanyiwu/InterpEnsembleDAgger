def program(robot):
    objects = robot.objects()
    bowls = [
        obj for obj in objects
        if "black" in obj.description.lower()
        and (obj.category in ("bowl", "ramekin")
             or any(name in obj.description.lower() for name in ("bowl", "ramekin")))
    ]
    bowl = min(bowls, key=lambda obj: obj.pos[0]**2 + obj.pos[1]**2)
    plate = next(obj for obj in objects if obj.category == "plate")
    robot.grasp(bowl)
    robot.place_on(plate)
