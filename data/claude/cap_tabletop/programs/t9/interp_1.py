def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description.lower())
    dark_words = ("forest", "dark green", "deep green", "olive", "hunter", "emerald", "moss", "pine", "bottle green")
    light_words = ("lime", "light", "bright", "neon", "mint", "pale", "chartreuse", "pastel", "lawn", "spring", "yellow")
    for o in objs:
        if o.category != "block":
            continue
        d = o.description.lower()
        is_dark = any(w in d for w in dark_words)
        is_plain_green = "green" in d and not any(w in d for w in light_words)
        if is_dark or is_plain_green:
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except Exception:
                pass
