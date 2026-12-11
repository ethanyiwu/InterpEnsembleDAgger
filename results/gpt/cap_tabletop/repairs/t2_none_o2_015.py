def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and "brown" in o.description.lower().split())
    cool = {"blue", "green", "cyan", "purple", "violet", "indigo",
            "teal", "turquoise", "aqua", "lavender"}
    blocks = [o for o in objects if o.category == "block"
              and cool.intersection(o.description.lower().replace("-", " ").split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    width, depth, _ = bowl.size
    dx = max(b.size[0] for b in blocks) + 0.003
    dy = max(b.size[1] for b in blocks) + 0.003
    cols = min(2, len(blocks))
    rows = (len(blocks) + cols - 1) // cols
    fits = (cols * dx / width) ** 2 + (rows * dy / depth) ** 2 <= 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            row, col = divmod(i, cols)
            count = min(cols, len(blocks) - row * cols)
            robot.place_at(x + (col - (count - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
