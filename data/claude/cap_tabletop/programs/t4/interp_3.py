def program(robot):
    yellow_words = ("yellow", "gold", "golden", "amber", "lemon", "mustard", "canary", "butter")
    exclude_words = ("orange", "red")
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "blue" in o.description.lower())
    for o in objs:
        if o.category != "block":
            continue
        d = o.description.lower()
        if any(w in d for w in yellow_words) and not any(w in d for w in exclude_words):
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
