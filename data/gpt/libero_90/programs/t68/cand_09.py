def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects if o.category == "mug"
               and all(c in o.description.lower() for c in ("yellow", "white")))
    plates = sorted((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plates[0])
