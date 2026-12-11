def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "yellow" in o.description and "white" in o.description)
    plates = [o for o in objs if o.category == "plate"]
    target = min(plates, key=lambda p: math.atan2(p.pos[1], p.pos[0]))
    robot.grasp(mug)
    robot.place_on(target)
