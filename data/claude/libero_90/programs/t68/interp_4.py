def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and o.description == "yellow and white mug")
    plates = [o for o in objs if o.category == "plate"]
    right = [p for p in plates if p.pos[1] < 0] or plates
    target = min(right, key=lambda p: math.hypot(p.pos[0] - mug.pos[0], p.pos[1] - mug.pos[1]))
    robot.grasp(mug)
    robot.place_on(target)
