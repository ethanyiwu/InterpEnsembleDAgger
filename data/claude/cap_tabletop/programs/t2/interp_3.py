def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    blues = ("blue", "cyan", "teal", "navy", "turquoise", "azure", "aqua")
    for o in objs:
        if o.category == "block" and any(c in o.description.lower() for c in blues):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
