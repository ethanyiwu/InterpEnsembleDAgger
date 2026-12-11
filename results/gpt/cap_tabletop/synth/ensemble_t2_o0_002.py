def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "brown" in obj.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo", "teal",
            "turquoise", "aqua", "lavender", "gray", "grey"}
    for obj in objects:
        if obj.category == "block" and cool.intersection(
            obj.description.lower().replace("-", " ").split()
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
