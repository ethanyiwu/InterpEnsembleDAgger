def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and o.description == "yellow and white mug")
    plates = [o for o in objs if o.category == "plate"]
    right_plate = min(plates, key=lambda p: p.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            continue
    robot.place_on(right_plate)
