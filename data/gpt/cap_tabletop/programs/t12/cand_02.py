def program(robot):
    objects = robot.objects()
    for obj in objects:
        if obj.category == "block" and obj.description == "red block":
            block = obj
        if obj.category == "bowl" and obj.description == "green bowl":
            bowl = obj
    robot.grasp(block)
    robot.place_on(bowl)
