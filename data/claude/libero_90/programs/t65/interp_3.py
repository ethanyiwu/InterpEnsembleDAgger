def program(robot):
    objs = robot.objects()
    cx = sum(o.pos[0] for o in objs) / len(objs)
    cy = sum(o.pos[1] for o in objs) / len(objs)
    mug = next(o for o in objs if o.category == "mug" and "red" in o.description.lower())
    plates = [o for o in objs if o.category == "plate"]
    left = [p for p in plates if p.pos[1] > cy] or plates
    target = max(left, key=lambda p: p.pos[1])
    robot.grasp(mug)
    robot.place_on(target)
