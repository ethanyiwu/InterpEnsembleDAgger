def program(robot):
    hues = {"red": 0, "orange": 30, "yellow": 60, "green": 120, "teal": 180,
            "cyan": 180, "turquoise": 175, "aqua": 180, "azure": 210,
            "sky": 200, "blue": 240, "navy": 240, "indigo": 275,
            "purple": 280, "violet": 270, "magenta": 300, "pink": 330,
            "brown": 30, "white": None, "black": None, "gray": None, "grey": None}
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "yellow" in o.description)
    for o in objs:
        if o.category != "block":
            continue
        hue = None
        for w in o.description.lower().split():
            if w in hues and hues[w] is not None:
                hue = hues[w]
                break
        if hue is not None and 175 <= hue <= 245:
            try:
                robot.grasp(o)
                robot.place_on(bowl)
            except PrimitiveError:
                pass
