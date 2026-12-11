def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "pink" in o.description.lower())
    for obj in objects:
        color = obj.description.lower().replace("-", " ")
        if obj.category == "block" and "forest green" in color:
            robot.grasp(obj)
            robot.place_on(bowl)
