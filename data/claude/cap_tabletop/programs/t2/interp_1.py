def program(robot):
    cool = ["green", "teal", "cyan", "blue", "purple", "violet"]
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description)
    blocks = [o for o in objs if o.category == "block"
              and any(c in o.description.lower().split() for c in cool)]
    for b in blocks:
        try:
            robot.grasp(b)
            robot.place_on(bowl)
        except PrimitiveError:
            try:
                robot.grasp(b)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
