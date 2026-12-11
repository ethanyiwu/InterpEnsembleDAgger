def program(robot):
    cool = ("blue", "green", "cyan", "purple", "violet", "teal", "turquoise", "navy", "indigo", "aqua")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    for o in objs:
        if o.category == "block" and any(c in o.description.lower() for c in cool):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(bowl)
                    break
                except PrimitiveError:
                    continue
