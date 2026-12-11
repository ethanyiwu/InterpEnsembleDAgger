def program(robot):
    objects = robot.objects()
    target, closest = None, float("inf")
    plate = None
    for obj in objects:
        if obj.category == "plate":
            plate = obj
        if obj.category == "ramekin":
            for bowl in objects:
                if bowl.category == "bowl" and "black" in bowl.description.lower():
                    distance = math.hypot(
                        bowl.pos[0] - obj.pos[0], bowl.pos[1] - obj.pos[1])
                    if distance < closest:
                        target, closest = bowl, distance
    robot.grasp(target)
    robot.place_on(plate)
