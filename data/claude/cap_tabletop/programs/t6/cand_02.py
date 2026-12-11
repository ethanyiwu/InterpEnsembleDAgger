def program(robot):
    ocean = ("blue", "cyan", "teal", "turquoise", "aqua", "navy", "azure", "sea", "ocean")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description.lower())
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in ocean)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(bowl)
