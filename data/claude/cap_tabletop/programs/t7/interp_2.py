def program(robot):
    words = ("blue", "green", "teal", "cyan", "turquoise", "aqua", "navy", "azure", "sea")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(w in o.description.lower() for w in words)]
    for b in blocks:
        try:
            robot.grasp(b)
            robot.place_on(bowl)
        except PrimitiveError:
            pass
