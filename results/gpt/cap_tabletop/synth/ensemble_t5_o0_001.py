def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "blue" in obj.description.lower().split())
    for obj in objects:
        if obj.category == "block" and {"yellow", "orange"}.intersection(
            obj.description.lower().split()
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
