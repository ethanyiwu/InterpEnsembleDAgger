def program(robot):
    plate = mug = pudding = None
    for obj in robot.objects():
        words = obj.description.lower().split()
        if obj.category == "plate":
            plate = obj
        elif "white" in words and "mug" in words:
            mug = obj
        elif "chocolate" in words and "pudding" in words:
            pudding = obj

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    x, y, _ = plate.pos
    clearance = (plate.size[1] + pudding.size[1]) / 2 + 0.03
    robot.place_at(x, y - clearance)
