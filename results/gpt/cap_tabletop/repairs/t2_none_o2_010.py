def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects
                if o.category == "bowl" and "brown" in o.description.lower())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    width = max(o.size[0] for o in blocks)
    half_depth = max(o.size[1] for o in blocks) / 2
    spacing = width + 0.004
    offset = (len(blocks) - 1) * spacing / 2
    radius = min(bowl.size[:2]) / 2
    fits = (offset + width / 2) ** 2 + half_depth ** 2 < radius ** 2

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x - offset + i * spacing, y)
        else:
            robot.place_on(bowl)
