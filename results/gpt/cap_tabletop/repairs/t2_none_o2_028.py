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

    width = max(o.size[0] for o in blocks)
    depth = max(o.size[1] for o in blocks)
    dx, dy = width + 0.002, depth + 0.002
    rows = 1 if len(blocks) <= 2 else 2
    spread = (2 <= len(blocks) <= 4
              and math.hypot(width + dx, depth + (rows - 1) * dy)
              <= min(bowl.size[:2]))
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if spread:
            robot.place_at(x + (i % 2 - 0.5) * dx,
                           y + (i // 2 - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
