def program(robot):
    cool = ("blue", "green", "cyan", "purple", "violet", "teal", "indigo", "turquoise", "navy")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower() for c in cool)]
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(bowl)
                break
            except PrimitiveError:
                continue
