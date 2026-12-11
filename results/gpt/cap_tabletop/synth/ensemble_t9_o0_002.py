def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "pink" in obj.description.lower())

    for obj in objects:
        if obj.category == "block" and any(
            color in obj.description.lower() for color in ("green", "brown", "forest")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
