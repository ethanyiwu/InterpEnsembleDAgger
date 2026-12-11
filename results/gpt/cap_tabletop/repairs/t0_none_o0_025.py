def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    cols = math.ceil(math.sqrt(len(blocks)))
    rows = math.ceil(len(blocks) / cols)
    sx, sy = dx + 0.002, dy + 0.002
    fits = math.hypot(((cols - 1) * sx + dx) / bowl.size[0],
                      ((rows - 1) * sy + dy) / bowl.size[1]) <= 1

    for i, block in enumerate(blocks):
        row, col = divmod(i, cols)
        count = min(cols, len(blocks) - row * cols)
        robot.grasp(block)
        if fits and len(blocks) > 1:
            robot.place_at(x + (col - (count - 1) / 2) * sx,
                           y + (row - (rows - 1) / 2) * sy)
        else:
            robot.place_on(bowl)
