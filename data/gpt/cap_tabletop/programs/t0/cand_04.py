def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and any(c in o.description.lower().split() for c in ("gray", "grey")))
    for obj in objects:
        if obj.category == "block" and any(
            c in obj.description.lower().split() for c in ("red", "orange", "yellow")
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
