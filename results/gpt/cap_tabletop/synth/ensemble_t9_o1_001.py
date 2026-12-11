def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "pink" in obj.description.lower().split())
    for obj in objects:
        words = obj.description.lower().replace("-", " ").split()
        if obj.category == "block" and {"forest", "green", "brown"}.intersection(words):
            robot.grasp(obj)
            robot.place_on(bowl)
