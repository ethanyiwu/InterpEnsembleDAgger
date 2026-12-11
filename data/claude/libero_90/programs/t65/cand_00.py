def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    red = [o for o in mugs if "red" in o.description.lower()]
    mug = red[0] if red else mugs[0]
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda p: p.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            mug = next(o for o in robot.objects() if o.description == mug.description)
    robot.place_on(left_plate)
