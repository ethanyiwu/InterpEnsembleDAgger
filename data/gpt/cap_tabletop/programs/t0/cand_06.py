def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if "gray bowl" in o.description.lower().replace("grey", "gray"))
    for obj in objects:
        words = obj.description.lower().split()
        if obj.category == "block" and any(
            color in words for color in ("red", "orange", "yellow", "pink")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
