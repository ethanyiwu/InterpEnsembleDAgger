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

    layouts = {
        1: [(0, 0)],
        2: [(-1, 0), (1, 0)],
        3: [(0, 1.4), (-1, -0.6), (1, -0.6)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
    }
    width = max(max(o.size[:2]) for o in blocks)
    offsets = [(0.55 * width * u, 0.55 * width * v)
               for u, v in layouts.get(len(blocks), [])]
    fits = offsets and all(
        ((2 * abs(dx) + width) / bowl.size[0]) ** 2
        + ((2 * abs(dy) + width) / bowl.size[1]) ** 2 <= 1
        for dx, dy in offsets
    )
    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            dx, dy = offsets[i]
            robot.place_at(x + dx, y + dy)
        else:
            robot.place_on(bowl)
