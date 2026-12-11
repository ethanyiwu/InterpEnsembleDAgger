def program(robot):
    warm = ("red", "orange", "yellow")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.lower())
    for o in objs:
        if o.category == "bowl":
            continue
        words = o.description.lower().split()
        if any(w in words for w in warm):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
