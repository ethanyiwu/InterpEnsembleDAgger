def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    cols = math.ceil(math.sqrt(len(blocks)))
    rows = (len(blocks) + cols - 1) // cols
    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    fits = math.hypot((cols * dx - 0.002) / bowl.size[0],
                      (rows * dy - 0.002) / bowl.size[1]) <= 1
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) > 1 and fits:
            row, col = divmod(i, cols)
            robot.place_at(x + (col - (cols - 1) / 2) * dx,
                           y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
