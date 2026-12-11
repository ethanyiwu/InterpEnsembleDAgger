def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "pink" in o.description.lower())
    woodland = {"green", "brown", "tan", "olive", "khaki", "beige",
                "forest", "moss", "sage"}
    for obj in objects:
        words = set(obj.description.lower().replace("-", " ").split())
        if obj.category == "block" and words & woodland:
            robot.grasp(obj)
            robot.place_on(bowl)
