def program(robot):
    objects = robot.objects()
    bowl = next((o for o in objects if o.category == "bowl"
                 and {"gray", "grey"}.intersection(o.description.lower().split())), None)
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if bowl is None or not blocks:
        return

    cols = math.ceil(math.sqrt(len(blocks)))
    rows = (len(blocks) + cols - 1) // cols
    width = max(o.size[0] for o in blocks)
    depth = max(o.size[1] for o in blocks)
    dx, dy = width + 0.002, depth + 0.002
    span_x = (cols - 1) * dx + width
    span_y = (rows - 1) * dy + depth
    fits = (span_x / bowl.size[0]) ** 2 + (span_y / bowl.size[1]) ** 2 <= 1
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            row, col = divmod(i, cols)
            robot.place_at(x + (col - (cols - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
