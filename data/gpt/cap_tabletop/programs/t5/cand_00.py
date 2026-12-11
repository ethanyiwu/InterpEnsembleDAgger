def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "blue" in o.description.lower())
    for obj in objects:
        if obj.category == "block" and "yellow" in obj.description.lower():
            robot.grasp(obj)
            robot.place_on(bowl)
