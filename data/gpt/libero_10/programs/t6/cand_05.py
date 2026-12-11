def program(robot):
    for obj in robot.objects():
        words = set(obj.description.lower().split())
        if obj.category == "plate":
            plate = obj
        elif {"white", "mug"} <= words:
            mug = obj
        elif {"chocolate", "pudding"} <= words:
            pudding = obj

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    x, y, _ = plate.pos
    gap = (plate.size[1] + pudding.size[1]) / 2 + 0.03
    robot.place_at(x, y - gap)
