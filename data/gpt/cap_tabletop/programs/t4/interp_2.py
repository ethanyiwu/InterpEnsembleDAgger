def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "blue" in o.description.lower().split())
    for obj in objects:
        if obj.category == "block" and any(
            color in obj.description.lower().split()
            for color in ("yellow", "gold", "golden", "orange", "red")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
