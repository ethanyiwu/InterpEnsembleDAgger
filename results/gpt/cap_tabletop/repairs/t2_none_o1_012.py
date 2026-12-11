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
    layout = {
        1: [(0, 0)],
        2: [(-0.53, 0), (0.53, 0)],
        3: [(0.70, 0), (-0.36, -0.53), (-0.36, 0.53)],
        4: [(-0.53, -0.53), (-0.53, 0.53), (0.53, -0.53), (0.53, 0.53)],
    }.get(len(blocks), [])
    offsets = [(u * dx, v * dy) for u, v in layout]
    fits = offsets and all(
        ((2 * abs(x) + o.size[0]) / bowl.size[0]) ** 2
        + ((2 * abs(y) + o.size[1]) / bowl.size[1]) ** 2 <= 1
        for o, (x, y) in zip(blocks, offsets)
    )

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            x, y = offsets[i]
            robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
        else:
            robot.place_on(bowl)
