def program(robot):
    objects = robot.objects()
    left, *_, right = sorted(
        (obj for obj in objects if obj.category == "plate"),
        key=lambda obj: obj.pos[1],
    )
    mugs = {obj.description: obj for obj in objects if obj.category == "mug"}
    robot.grasp(mugs["white mug"])
    robot.place_on(left)
    robot.grasp(mugs["yellow and white mug"])
    robot.place_on(right)
