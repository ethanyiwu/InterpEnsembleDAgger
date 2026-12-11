def program(robot):
    cool = {"green", "teal", "cyan", "blue", "purple", "gray", "grey", "silver"}
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    for o in objs:
        if o.category != "block":
            continue
        words = set(o.description.lower().split())
        if words & cool:
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
