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
    cols = math.ceil(math.sqrt(len(blocks)))
    rows = (len(blocks) + cols - 1) // cols
    dx = max(o.size[0] for o in blocks) + 0.003
    dy = max(o.size[1] for o in blocks) + 0.003
    for i, block in enumerate(blocks):
        row, col = divmod(i, cols)
        count = min(cols, len(blocks) - row * cols)
        robot.grasp(block)
        robot.place_at(x + (col - (count - 1) / 2) * dx,
                       y + (row - (rows - 1) / 2) * dy)
