def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "red" in o.description.lower())
    plates = [o for o in objs if o.category == "plate"]
    left = [p for p in plates if p.pos[1] > mug.pos[1]]
    if left:
        target = min(left, key=lambda p: math.hypot(p.pos[0] - mug.pos[0], p.pos[1] - mug.pos[1]))
    else:
        target = max(plates, key=lambda p: p.pos[1])
    robot.grasp(mug)
    robot.place_on(target)
