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
    cols = min(2, len(blocks))
    rows = min(2, (len(blocks) + 1) // 2)
    dx = min(1.05 * max(o.size[0] for o in blocks), bowl.size[0] / 3)
    dy = min(1.05 * max(o.size[1] for o in blocks), bowl.size[1] / 3)

    for i, block in enumerate(blocks):
        row, col = divmod(i, cols)
        robot.grasp(block)
        if row < rows:
            robot.place_at(x + (col - (cols - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
