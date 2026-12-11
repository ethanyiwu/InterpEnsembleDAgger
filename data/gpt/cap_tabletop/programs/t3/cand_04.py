def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "teal", "turquoise", "purple", "violet", "indigo"}
    for obj in objects:
        if obj.category == "block" and cool.intersection(obj.description.lower().split()):
            robot.grasp(obj)
            robot.place_on(bowl)
