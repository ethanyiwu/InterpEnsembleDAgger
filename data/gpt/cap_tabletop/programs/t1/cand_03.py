def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "gray" in o.description.lower())
    for obj in objects:
        if obj.category == "block" and any(
            color in obj.description.lower().split()
            for color in ("red", "orange", "yellow", "pink")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
