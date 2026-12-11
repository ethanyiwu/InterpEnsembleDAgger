def program(robot):
    warm = ("red", "orange", "yellow", "pink", "magenta", "gold", "brown", "maroon", "crimson", "amber", "coral")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.lower()
                or o.category == "bowl" and "grey" in o.description.lower())
    for o in objs:
        if o.category == "block" and any(c in o.description.lower().split() for c in warm):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(bowl)
                    break
                except PrimitiveError:
                    pass
