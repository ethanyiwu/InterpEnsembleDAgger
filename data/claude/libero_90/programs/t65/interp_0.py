def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.description == "red mug")
    plates = [o for o in objs if o.category == "plate"]
    target = max(plates, key=lambda p: p.pos[1])
    robot.grasp(mug)
    robot.place_on(target)
