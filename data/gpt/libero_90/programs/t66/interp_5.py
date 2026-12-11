def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects if o.category == "mug"
               and "red" in "".join(c if c.isalpha() else " " for c in o.description.lower()).split())
    plate = min((o for o in objects if o.category == "plate"), key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plate)
