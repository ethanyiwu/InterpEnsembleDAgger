def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    reds = [o for o in mugs if "red" in o.description.lower().split()]
    exact = [o for o in reds if o.description.lower() == "red mug"]
    mug = (exact or reds or mugs)[0]
    plates = [o for o in objs if o.category == "plate"]
    plate = min(plates, key=lambda o: o.pos[1])  # right = smallest y
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
