def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "pink" in o.description.lower().split()]
    for obj in objects:
        words = set(obj.description.lower().replace("-", " ").split())
        if obj.category == "block" and words & {"green", "forest"}:
            robot.grasp(obj)
            robot.place_on(bowls[0])
