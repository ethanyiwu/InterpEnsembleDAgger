def program(robot):
    warm = ["red", "orange", "yellow", "pink", "gold", "amber", "crimson", "scarlet", "maroon", "coral", "salmon"]
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description.lower() or "grey" in o.description.lower() and o.category == "bowl")
    for o in objs:
        if o.category != "block":
            continue
        d = o.description.lower()
        if any(w in d for w in warm):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
