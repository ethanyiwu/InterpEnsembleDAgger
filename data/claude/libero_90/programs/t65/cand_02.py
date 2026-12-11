def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]
    plates = [o for o in objs if o.category == "plate"]
    mug = mugs[0]
    plate = max(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
