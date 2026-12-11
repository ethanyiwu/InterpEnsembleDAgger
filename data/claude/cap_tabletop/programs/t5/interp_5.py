def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description.lower())
    sun_words = ("yellow", "white", "gold", "cream", "ivory")
    for o in objs:
        d = o.description.lower()
        if o.category == "block" and any(w in d for w in sun_words):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
