def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "navy", "aqua", "azure", "sea")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description)
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    for b in blocks:
        try:
            robot.grasp(b)
            robot.place_on(bowl)
        except PrimitiveError:
            robot.grasp(b)
            robot.place_on(bowl)
