def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]
    if not mugs:
        mugs = [o for o in objs if "red" in o.description.lower()]
    mug = mugs[0]
    plates = [o for o in objs if o.category == "plate"]
    right_plate = min(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            mug = [o for o in robot.objects() if o.description == mug.description][0]
    robot.place_on(right_plate)
