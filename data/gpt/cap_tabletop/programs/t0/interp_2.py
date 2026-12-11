def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "gray" in o.description.lower().split())
    warm = {"red", "orange", "yellow", "pink", "coral", "brown", "tan", "gold"}
    for obj in objects:
        if obj.category == "block" and warm.intersection(obj.description.lower().split()):
            robot.grasp(obj)
            robot.place_on(bowl)
