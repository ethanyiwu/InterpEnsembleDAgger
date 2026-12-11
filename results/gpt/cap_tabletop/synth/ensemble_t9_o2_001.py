def program(robot):
    objects = robot.objects()
    bowl = next(obj for obj in objects
                if obj.category == "bowl" and "pink" in obj.description.lower().split())
    x, y, _ = bowl.pos
    for obj in objects:
        if obj.category == "block" and {"green", "forest"}.intersection(
            obj.description.lower().replace("-", " ").split()
        ):
            robot.grasp(obj)
            robot.place_at(x, y)
