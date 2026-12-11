def program(robot):
    objs = robot.objects()
    mug = next(o for o in objs if o.category == "mug" and "red" in o.description.lower())
    plates = [o for o in objs if o.category == "plate"]
    right_plate = min(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except Exception:
            mug = next(o for o in robot.objects() if o.category == "mug" and "red" in o.description.lower())
    robot.place_on(right_plate)
