def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "navy", "aquamarine")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description.lower())
    for o in objs:
        if o.category == "block" and any(c in o.description.lower() for c in ocean):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
