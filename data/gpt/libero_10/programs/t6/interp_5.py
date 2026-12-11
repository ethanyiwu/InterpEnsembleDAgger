def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    cup = next(o for o in objects
               if "white" in o.description.lower()
               and ("mug" in o.description.lower()
                    or "cup" in o.description.lower()
                    or o.category in ("mug", "cup")))
    pudding = next(o for o in objects
                   if "chocolate" in o.description.lower()
                   and "pudding" in o.description.lower())

    robot.grasp(cup)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(
        plate.pos[0],
        plate.pos[1] - plate.size[1] / 2 - pudding.size[1] / 2 - 0.02
    )
