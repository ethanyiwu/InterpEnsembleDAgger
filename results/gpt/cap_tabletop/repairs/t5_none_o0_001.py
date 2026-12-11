def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "blue" in o.description.lower().split())
    for obj in objects:
        if obj.category == "block" and {"yellow", "orange"}.intersection(
            obj.description.lower().split()
        ):
            robot.grasp(obj)
            robot.place_on(bowl)
