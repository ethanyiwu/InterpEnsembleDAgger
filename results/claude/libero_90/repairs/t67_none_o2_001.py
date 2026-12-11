def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    exact = [o for o in mugs if o.description.strip().lower() == "white mug"]
    if exact:
        mug = exact[0]
    else:
        cands = [o for o in mugs if "white" in o.description.lower()] or mugs
        mug = min(cands, key=lambda o: len(o.description.split()))
    plates = [o for o in objs if o.category == "plate"]
    # "left" is from the viewer's (camera facing the robot) perspective -> smaller y
    left_plate = min(plates, key=lambda o: o.pos[1])
    last_err = None
    for _ in range(3):
        try:
            robot.grasp(mug)
            last_err = None
            break
        except Exception as e:
            last_err = e
    if last_err is not None:
        raise last_err
    robot.place_on(left_plate)
