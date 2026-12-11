def program(robot):
    mug = plate = None
    for obj in robot.objects():
        if obj.category == "mug" and "red" in obj.description.lower():
            mug = obj
        if obj.category == "plate":
            if plate is None or obj.pos[1] < plate.pos[1]:
                plate = obj
    robot.grasp(mug)
    robot.place_on(plate)
