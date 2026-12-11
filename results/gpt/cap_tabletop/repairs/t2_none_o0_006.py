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
    width, depth = 0.85 * bowl.size[0], 0.85 * bowl.size[1]
    cols = min(len(blocks), max(1, int(width / dx)))
    rows = (len(blocks) + cols - 1) // cols
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if cols * dx <= width and rows * dy <= depth:
            row, col = divmod(i, cols)
            row_length = min(cols, len(blocks) - row * cols)
            robot.place_at(x + (col - (row_length - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
