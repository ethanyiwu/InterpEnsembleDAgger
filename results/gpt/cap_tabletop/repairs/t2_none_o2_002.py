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

    step = max(max(o.size[:2]) for o in blocks) + 0.002
    layouts = {
        1: [(0, 0)],
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -0.4), (0.5, -0.4), (0, 0.6)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }
    offsets = layouts.get(len(blocks), [])
    x, y, _ = bowl.pos
    rx, ry = (d / 2 for d in bowl.size[:2])
    fits = offsets and all(
        ((abs(dx) * step + block.size[0] / 2) / rx) ** 2
        + ((abs(dy) * step + block.size[1] / 2) / ry) ** 2 <= 1
        for block, (dx, dy) in zip(blocks, offsets)
    )

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            dx, dy = offsets[i]
            robot.place_at(x + dx * step, y + dy * step)
        else:
            robot.place_on(bowl)
