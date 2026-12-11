def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "red" in o.description.lower())
    plates = [o for o in objs if o.category == "plate"]
    target = min(plates, key=lambda o: o.pos[1])
    robot.grasp(mug)
    robot.place_on(target)
