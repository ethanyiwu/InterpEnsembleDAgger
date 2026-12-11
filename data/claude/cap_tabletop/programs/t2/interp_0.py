def program(robot):
    cool = ["green", "teal", "cyan", "blue", "turquoise", "aqua", "navy", "azure", "cobalt", "indigo"]
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description.lower())
    for o in objs:
        if o.category != "block":
            continue
        words = o.description.lower().split()
        if any(w in cool for w in words):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
