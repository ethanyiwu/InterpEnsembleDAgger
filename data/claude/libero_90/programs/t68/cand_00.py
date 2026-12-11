def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    mug = next((o for o in mugs if o.description == "yellow and white mug"), None)
    if mug is None:
        mug = next(o for o in mugs if "yellow" in o.description and "white" in o.description)
    plates = [o for o in objs if o.category == "plate"]
    right_plate = min(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            pass
    robot.place_on(right_plate)
