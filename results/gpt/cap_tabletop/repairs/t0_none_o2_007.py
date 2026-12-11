def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    cols = min(2, len(blocks))
    rows = (len(blocks) + cols - 1) // cols
    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    step_x, step_y = dx + 0.004, dy + 0.004
    width = (cols - 1) * step_x + dx
    depth = (rows - 1) * step_y + dy
    fits = (width / bowl.size[0]) ** 2 + (depth / bowl.size[1]) ** 2 < 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            row, col = divmod(i, cols)
            robot.place_at(x + (col - (cols - 1) / 2) * step_x,
                           y + (row - (rows - 1) / 2) * step_y)
        else:
            robot.place_on(bowl)
