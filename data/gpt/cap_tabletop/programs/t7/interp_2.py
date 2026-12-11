def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "yellow" in o.description.lower().split())
    colors = {"blue", "cyan", "turquoise", "teal", "green"}
    for obj in objects:
        if obj.category == "block" and colors.intersection(obj.description.lower().split()):
            robot.grasp(obj)
            robot.place_on(bowl)
