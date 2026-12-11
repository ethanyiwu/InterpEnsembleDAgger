def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "yellow" in o.description and "white" in o.description)
    plates = [o for o in objs if o.category == "plate"]
    right_plate = min(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            mug = next(o for o in robot.objects() if o.category == "mug" and "yellow" in o.description and "white" in o.description)
    robot.place_on(right_plate)
