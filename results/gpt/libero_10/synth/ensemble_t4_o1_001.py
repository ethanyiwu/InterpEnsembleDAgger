def program(robot):
    objects = robot.objects()
    plates = [obj for obj in objects if obj.category == "plate"]
    mugs = {obj.description: obj for obj in objects if obj.category == "mug"}
    left = min(plates, key=lambda obj: obj.pos[1])
    right = max(plates, key=lambda obj: obj.pos[1])

    robot.grasp(mugs["white mug"])
    robot.place_on(left)
    robot.grasp(mugs["yellow and white mug"])
    robot.place_on(right)
