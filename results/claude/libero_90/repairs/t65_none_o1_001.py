def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]
    if not mugs:
        mugs = [o for o in objs if "red" in o.description.lower()]
    mug = mugs[0]
    plates = [o for o in objs if o.category == "plate"]
    # "left" is from the viewer's/camera's perspective, facing the robot: smaller y
    left_plate = min(plates, key=lambda o: o.pos[1])
    for _ in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            mug = next(o for o in robot.objects() if o.description == mug.description)
    left_plate = next((p for p in robot.objects() if p.category == "plate"
                       and abs(p.pos[0] - left_plate.pos[0]) < 0.05
                       and abs(p.pos[1] - left_plate.pos[1]) < 0.05), left_plate)
    robot.place_on(left_plate)
