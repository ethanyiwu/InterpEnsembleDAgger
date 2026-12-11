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
    depth = max(o.size[1] for o in blocks)
    dx = (width + 0.002) / 2 if len(blocks) > 1 else 0
    dy = (depth + 0.002) / 2 if len(blocks) > 2 else 0
    fits = len(blocks) <= 4 and (
        ((2 * dx + width) / bowl.size[0]) ** 2
        + ((2 * dy + depth) / bowl.size[1]) ** 2 <= 1
    )

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x + (2 * (i % 2) - 1) * dx,
                           y + (2 * (i // 2) - 1) * dy)
        else:
            robot.place_on(bowl)
