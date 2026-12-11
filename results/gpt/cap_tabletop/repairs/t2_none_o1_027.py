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

    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    xs = (-0.55 * dx, 0.55 * dx) if len(blocks) > 1 else (0,)
    ys = (-0.55 * dy, 0.55 * dy) if len(blocks) > 2 else (0,)
    offsets = [(a, b) for b in ys for a in xs]
    width, depth, _ = bowl.size
    fits = len(blocks) <= len(offsets) and all(
        ((2 * abs(a) + dx) / width) ** 2
        + ((2 * abs(b) + dy) / depth) ** 2 < 1
        for a, b in offsets
    )

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            a, b = offsets[i]
            robot.place_at(x + a, y + b)
        else:
            robot.place_on(bowl)
