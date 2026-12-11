def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl"
                and "gray" in obj.description.lower().replace("grey", "gray").split())

    for obj in objects:
        words = obj.description.lower().replace("-", " ").split()
        if obj.category == "block" and any(
            color in words for color in ("red", "orange", "yellow", "pink")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
