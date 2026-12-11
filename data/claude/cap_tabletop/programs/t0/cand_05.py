def program(robot):
    hues = {"red": 0, "maroon": 0, "crimson": 348, "pink": 350, "magenta": 310, "coral": 16,
            "orange": 30, "brown": 30, "amber": 45, "gold": 50, "yellow": 60,
            "lime": 90, "green": 120, "teal": 175, "cyan": 180, "blue": 240,
            "indigo": 265, "violet": 270, "purple": 280}

    def hue(o):
        for w in o.description.lower().replace("-", " ").split():
            if w in hues:
                return hues[w]
        return None

    def is_warm(h):
        return h is not None and (h <= 75 or h >= 300)

    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    target = next(b for b in bowls
                  if set(b.description.lower().split()) & {"gray", "grey", "silver"})
    blocks = [o for o in objs if o.category == "block" and is_warm(hue(o))]
    blocks.sort(key=lambda o: math.dist(o.pos[:2], target.pos[:2]))

    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except Exception:
                continue
