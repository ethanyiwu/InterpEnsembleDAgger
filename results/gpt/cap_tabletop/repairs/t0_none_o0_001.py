def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    blocks = [o for o in objects if o.category == "block"
              and {"red", "orange", "yellow", "pink"} & set(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    middle_row = sum(i // 2 for i in range(len(blocks))) / len(blocks)

    for i, block in enumerate(blocks):
        row, col = divmod(i, 2)
        cols = min(2, len(blocks) - 2 * row)
        robot.grasp(block)
        robot.place_at(x + (col - (cols - 1) / 2) * dx,
                       y + (row - middle_row) * dy)
