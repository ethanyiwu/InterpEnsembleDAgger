def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "pink" in o.description.lower())
    x, y, _ = bowl.pos
    for obj in objects:
        if obj.category == "block" and any(
            color in obj.description.lower() for color in ("green", "forest")
        ):
            robot.grasp(obj)
            robot.place_at(x, y)
