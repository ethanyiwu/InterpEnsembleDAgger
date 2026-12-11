def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if {"blue", "bowl"} <= set(o.description.lower().split()))
    for obj in objects:
        if {"yellow", "block"} <= set(obj.description.lower().split()):
            robot.grasp(obj)
            robot.place_on(bowl)
