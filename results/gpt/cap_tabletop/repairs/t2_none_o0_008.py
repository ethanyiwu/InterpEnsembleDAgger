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
    dx = min(0.55 * width, max(0, (bowl.size[0] - width) / 2))
    dy = min(0.55 * depth, max(0, (bowl.size[1] - depth) / 2))

    if len(blocks) == 1:
        slots = [(0, 0)]
    elif len(blocks) == 2:
        slots = [(-1, 0), (1, 0)] if dx >= dy else [(0, -1), (0, 1)]
    else:
        slots = [(-1, -1), (1, 1), (-1, 1), (1, -1)]

    for i, block in enumerate(blocks):
        sx, sy = slots[i % len(slots)]
        robot.grasp(block)
        robot.place_at(x + sx * dx, y + sy * dy)
