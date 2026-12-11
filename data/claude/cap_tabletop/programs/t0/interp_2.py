def program(robot):
    warm = ["red", "orange", "yellow", "pink", "magenta", "brown", "purple",
            "maroon", "crimson", "violet", "coral", "salmon", "gold", "amber"]
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.lower()
                or o.category == "bowl" and "grey" in o.description.lower())
    for o in objs:
        if o.category != "block":
            continue
        words = o.description.lower().split()
        if any(w in words for w in warm):
            try:
                robot.grasp(o)
            except Exception:
                continue
            robot.place_on(bowl)
