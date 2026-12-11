def program(robot):
    ocean = ("blue", "cyan", "teal", "navy", "turquoise", "aqua")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description)
    for b in objs:
        if b.category == "block" and any(c in b.description for c in ocean):
            for _ in range(3):
                try:
                    robot.grasp(b)
                    robot.place_on(bowl)
                    break
                except PrimitiveError:
                    continue
