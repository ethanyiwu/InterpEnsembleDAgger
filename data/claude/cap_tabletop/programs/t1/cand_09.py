def program(robot):
    hues = {"red": 0, "crimson": 350, "maroon": 0, "pink": 330, "magenta": 300, "coral": 16,
            "orange": 30, "amber": 45, "gold": 50, "brown": 30, "yellow": 60,
            "green": 120, "cyan": 180, "blue": 240, "purple": 280, "violet": 270}

    def color(o):
        words = o.description.lower().replace(o.category, "").split()
        return words[0] if words else ""

    def is_warm(o):
        h = hues.get(color(o))
        return h is not None and (h <= 65 or h >= 300)

    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    target = next((b for b in bowls if color(b) in ("gray", "grey")), None)
    if target is None:
        return
    blocks = sorted((o for o in objs if o.category == "block" and is_warm(o)),
                    key=lambda o: math.dist(o.pos[:2], robot.gripper_pos()[:2]))
    for b in blocks:
        for _ in range(3):
            try:
                robot.grasp(b)
                robot.place_on(target)
                break
            except Exception:
                continue
