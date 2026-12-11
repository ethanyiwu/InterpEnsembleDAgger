def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "brown" in obj.description.lower().split())
    cool = {"blue", "cyan", "green", "purple", "teal", "turquoise", "indigo", "violet"}
    for obj in objects:
        if obj.category == "block" and cool.intersection(obj.description.lower().split()):
            robot.grasp(obj)
            robot.place_on(bowl)
