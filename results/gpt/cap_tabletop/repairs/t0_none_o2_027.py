def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm_colors = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm_colors.intersection(o.description.lower().split())]

    count = len(blocks)
    if count <= 1:
        for block in blocks:
            robot.grasp(block)
            robot.place_on(bowl)
        return

    x, y, _ = bowl.pos
    columns = math.ceil(math.sqrt(count))
    rows = math.ceil(count / columns)
    dx = max(block.size[0] for block in blocks) + 0.003
    dy = max(block.size[1] for block in blocks) + 0.003

    for i, block in enumerate(blocks):
        row, column = divmod(i, columns)
        row_size = min(columns, count - row * columns)
        robot.grasp(block)
        robot.place_at(x + (column - (row_size - 1) / 2) * dx,
                       y + (row - (rows - 1) / 2) * dy)
