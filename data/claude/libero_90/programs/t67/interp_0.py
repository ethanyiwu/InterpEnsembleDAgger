def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and o.description == "white mug")
    plate = max((o for o in objs if o.category == "plate"), key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(plate)
