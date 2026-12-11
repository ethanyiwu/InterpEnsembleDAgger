def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    exact = [o for o in mugs if o.description.strip().lower() == "white mug"]
    if exact:
        mug = exact[0]
    else:
        whites = [o for o in mugs if "white" in o.description.lower()]
        mug = min(whites or mugs, key=lambda o: len(o.description))
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            continue
    robot.place_on(left_plate)
