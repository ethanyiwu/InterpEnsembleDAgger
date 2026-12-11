def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if any(name in o.description.lower()
                       for name in ("gray bowl", "grey bowl")))
    for obj in objects:
        words = obj.description.lower().replace("-", " ").split()
        if obj.category == "block" and any(
            color in words for color in ("red", "orange", "yellow", "pink")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
