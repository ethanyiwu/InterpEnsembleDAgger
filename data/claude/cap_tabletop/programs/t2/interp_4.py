def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "brown" in o.description.lower())
    for o in objs:
        if o.category != "block":
            continue
        words = o.description.lower().split()
        if "blue" in words or "green" in words:
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
