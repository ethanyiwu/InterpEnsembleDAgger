def program(robot):
    hue = {"green": 120, "forest": 120, "emerald": 140, "jade": 150, "olive": 80,
           "lime": 90, "moss": 95, "teal": 175, "cyan": 180, "blue": 230,
           "red": 0, "pink": 330, "purple": 280, "yellow": 55, "orange": 30}
    def color(o):
        for w in o.description.lower().replace("-", " ").split():
            if w in hue:
                return hue[w]
        return None
    objs = robot.objects()
    bowls = [o for o in objs if "bowl" in o.description.lower().split()]
    target = min(bowls, key=lambda o: abs((color(o) if color(o) is not None else 999) - 330))
    targets = [o for o in objs if o not in bowls and "block" in o.category
               and color(o) is not None and 75 <= color(o) <= 160]
    for b in sorted(targets, key=lambda o: math.dist(o.pos[:2], target.pos[:2])):
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except Exception:
                continue
