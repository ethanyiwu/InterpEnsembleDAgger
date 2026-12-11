def program(robot):
    objects = robot.objects()
    for obj in objects:
        if obj.category == "bowl" and "blue" in obj.description:
            bowl = obj
            break
    for obj in objects:
        if obj.category == "block" and "yellow" in obj.description:
            robot.grasp(obj)
            robot.place_on(bowl)
