def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects if o.category == "mug"
               and "yellow" in o.description.lower()
               and "white" in o.description.lower())
    plate = min((o for o in objects if o.category == "plate"
                 and o.pos[1] < mug.pos[1]),
                key=lambda o: sum((a - b) ** 2 for a, b in zip(o.pos, mug.pos)))
    robot.grasp(mug)
    robot.place_on(plate)
