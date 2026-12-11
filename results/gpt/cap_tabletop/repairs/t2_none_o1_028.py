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
    width, depth, _ = bowl.size
    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    column_spacing = dx + 0.004
    row_spacing = dy + 0.004 if len(blocks) > 2 else 0
    fits = (1 < len(blocks) <= 4
            and ((dx + column_spacing) / width) ** 2
            + ((dy + row_spacing) / depth) ** 2 < 1)

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x + (i % 2 - 0.5) * column_spacing,
                           y + (i // 2 - 0.5) * row_spacing)
        else:
            robot.place_on(bowl)
