def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "yellow" in o.description.lower())
    for obj in objects:
        if obj.category == "block":
            color = obj.description.lower()
            if "blue" in color or "cyan" in color:
                robot.grasp(obj)
                robot.place_on(bowl)
