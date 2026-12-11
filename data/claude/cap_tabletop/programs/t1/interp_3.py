def program(robot):
    hues = {
        "red": 0, "orange": 30, "yellow": 60, "gold": 50, "brown": 30,
        "pink": 340, "magenta": 300, "purple": 280, "violet": 270,
        "green": 120, "lime": 90, "cyan": 180, "teal": 180, "blue": 240,
    }
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description)
    for o in objs:
        if o.category != "block":
            continue
        hue = next((h for name, h in hues.items() if name in o.description.lower()), None)
        if hue is not None and (hue <= 60 or hue >= 330):
            robot.grasp(o)
            robot.place_on(bowl)
