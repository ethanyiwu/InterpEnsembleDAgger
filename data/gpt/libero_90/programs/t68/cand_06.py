def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects if o.category == "mug"
               and all(color in o.description.lower().split()
                       for color in ("yellow", "white")))
    plates = sorted((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plates[0])
