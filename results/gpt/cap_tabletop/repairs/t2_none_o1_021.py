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

    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    offsets = {
        1: [(0, 0)],
        2: [(-dx / 2, 0), (dx / 2, 0)],
        3: [(-dx / 2, -dy / 3), (dx / 2, -dy / 3), (0, 2 * dy / 3)],
        4: [(sx * dx / 2, sy * dy / 2) for sy in (-1, 1) for sx in (-1, 1)],
    }.get(len(blocks), ())

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    fits = offsets and all(
        ((2 * abs(ox) + block.size[0]) / width) ** 2
        + ((2 * abs(oy) + block.size[1]) / depth) ** 2 <= 1
        for block, (ox, oy) in zip(blocks, offsets)
    )
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            ox, oy = offsets[i]
            robot.place_at(x + ox, y + oy)
        else:
            robot.place_on(bowl)
