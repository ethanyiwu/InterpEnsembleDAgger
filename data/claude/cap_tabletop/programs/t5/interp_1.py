def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description.lower())
    for o in objs:
        if o.category != "block":
            continue
        d = o.description.lower()
        if "yellow" in d or "orange" in d:
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
