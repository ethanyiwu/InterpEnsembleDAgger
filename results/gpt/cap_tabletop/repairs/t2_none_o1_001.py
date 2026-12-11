def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]

    slots = []
    if 2 <= len(blocks) <= 4:
        dx = max(o.size[0] for o in blocks) + 0.002
        dy = max(o.size[1] for o in blocks) + 0.002
        rows = (0,) if len(blocks) == 2 else (-dy / 2, dy / 2)
        if (2 * dx / bowl.size[0])**2 + ((dy + 2 * max(rows)) / bowl.size[1])**2 <= 1:
            x, y, _ = bowl.pos
            slots = [(x + u, y + v) for v in rows for u in (-dx / 2, dx / 2)]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots:
            robot.place_at(*slots[i])
        else:
            robot.place_on(bowl)
