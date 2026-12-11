def program(robot):
    hues = {"red": 0, "crimson": 0, "scarlet": 0, "maroon": 0, "pink": 345,
            "magenta": 320, "orange": 30, "brown": 30, "amber": 45,
            "gold": 50, "golden": 50, "yellow": 60}
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "gray" in o.description
                or o.category == "bowl" and "grey" in o.description)

    def red_dist(o):
        for w in o.description.lower().split():
            if w in hues:
                h = hues[w]
                return min(h, 360 - h)
        return None

    warm = [(red_dist(o), o) for o in objs if o.category == "block" and red_dist(o) is not None]
    if not warm:
        return
    best = min(d for d, _ in warm)
    for d, o in warm:
        if d == best:
            robot.grasp(o)
            robot.place_on(bowl)
