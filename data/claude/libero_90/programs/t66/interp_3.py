def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "red" in o.description.lower())
    plates = [o for o in objs if o.category == "plate"]
    right = [p for p in plates if p.pos[1] < 0]
    target = min(right, key=lambda p: abs(p.pos[1])) if right else min(plates, key=lambda p: p.pos[1])
    robot.grasp(mug)
    robot.place_on(target)
