def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.description == "white mug")
    plates = [o for o in objs if o.category == "plate"]
    target = max(plates, key=lambda p: math.atan2(p.pos[1], p.pos[0]))
    robot.grasp(mug)
    robot.place_on(target)
