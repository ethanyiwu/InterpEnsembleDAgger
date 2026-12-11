def program(robot):
    import math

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
    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    columns = math.isqrt(len(blocks) - 1) + 1
    rows = (len(blocks) + columns - 1) // columns

    for i, block in enumerate(blocks):
        row, column = divmod(i, columns)
        in_row = min(columns, len(blocks) - row * columns)
        robot.grasp(block)
        robot.place_at(x + (column - (in_row - 1) / 2) * dx,
                       y + (row - (rows - 1) / 2) * dy)
