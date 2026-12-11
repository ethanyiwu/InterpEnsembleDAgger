def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    x, y, _ = bowl.pos
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}

    for obj in objects:
        words = obj.description.lower().replace("-", " ").split()
        if obj.category == "block" and cool.intersection(words):
            robot.grasp(obj)
            robot.place_at(x, y)
