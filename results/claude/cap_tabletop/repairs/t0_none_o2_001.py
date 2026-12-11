def program(robot):
    warm = ("red", "orange", "yellow", "gold", "amber", "crimson", "maroon", "coral")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl"
                and any(g in o.description.lower().split() for g in ("gray", "grey")))
    for o in objs:
        if o.category == "block" and any(c in o.description.lower().split() for c in warm):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(bowl)
                    break
                except PrimitiveError:
                    pass
