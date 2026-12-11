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

    cols = min(2, len(blocks))
    rows = (len(blocks) + cols - 1) // cols
    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    fits = (cols * dx / bowl.size[0]) ** 2 + (rows * dy / bowl.size[1]) ** 2 < 1
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            row, col = divmod(i, cols)
            count = min(cols, len(blocks) - row * cols)
            robot.place_at(x + (col - (count - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
