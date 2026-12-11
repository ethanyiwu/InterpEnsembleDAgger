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
    spacing = max(max(o.size[:2]) for o in blocks) + 0.002
    rows = (len(blocks) + 1) // 2
    fits = 2 * spacing <= bowl.size[0] and rows * spacing <= bowl.size[1]

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if len(blocks) > 1 and fits:
            row, col = divmod(i, 2)
            cols = min(2, len(blocks) - 2 * row)
            robot.place_at(x + (col - (cols - 1) / 2) * spacing,
                           y + (row - (rows - 1) / 2) * spacing)
        else:
            robot.place_on(bowl)
