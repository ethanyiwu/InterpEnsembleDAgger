def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "yellow" in o.description.lower())
    for obj in objects:
        colors = obj.description.lower().replace("-", " ").split()
        if obj.category == "block" and any(
            c in colors for c in ("blue", "cyan", "turquoise", "teal")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
