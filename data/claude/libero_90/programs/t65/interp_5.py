def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "red" in o.description.lower())
    plates = [o for o in objs if o.category == "plate"]
    target = max(plates, key=lambda p: math.atan2(p.pos[1], p.pos[0]))
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            continue
    robot.place_on(target)
