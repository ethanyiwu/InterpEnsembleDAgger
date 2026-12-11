def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    exact = [o for o in mugs if o.description.strip().lower() == "white mug"]
    if exact:
        mug = exact[0]
    else:
        cands = [o for o in mugs if "white" in o.description.lower()] or mugs
        mug = min(cands, key=lambda o: len(o.description))
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            mug = next(o for o in robot.objects() if o.description == mug.description)
    robot.place_on(left_plate)
