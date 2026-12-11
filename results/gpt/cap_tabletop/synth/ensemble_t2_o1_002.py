def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and obj.description.lower() == "brown bowl")
    cool = {"blue", "green", "cyan", "teal", "turquoise", "aqua"}
    for obj in objects:
        if obj.category == "block" and cool.intersection(
                obj.description.lower().replace("-", " ").split()):
            robot.grasp(obj)
            robot.place_on(bowl)
