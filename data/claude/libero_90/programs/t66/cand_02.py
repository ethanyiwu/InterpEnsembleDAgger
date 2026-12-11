def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]
    plates = [o for o in objs if o.category == "plate"]
    mug = mugs[0]
    plate = min(plates, key=lambda p: p.pos[1])  # right = smallest y
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
