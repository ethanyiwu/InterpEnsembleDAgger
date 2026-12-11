def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    count = len(blocks)
    rows = (count + 1) // 2
    dx = max(o.size[0] for o in blocks) + 0.004
    dy = max(o.size[1] for o in blocks) + 0.004
    width = (2 * dx - 0.004) / bowl.size[0]
    depth = (rows * dy - 0.004) / bowl.size[1]
    spread = count > 1 and width**2 + depth**2 <= 1
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if spread:
            row, col = divmod(i, 2)
            in_row = min(2, count - 2 * row)
            robot.place_at(x + (col - (in_row - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
