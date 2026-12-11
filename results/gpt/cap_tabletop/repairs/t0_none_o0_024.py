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
    width, depth, _ = bowl.size
    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    rows = (len(blocks) + 1) // 2
    spread = len(blocks) > 1 and (2 * dx / width)**2 + (rows * dy / depth)**2 < 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if spread:
            row, col = divmod(i, 2)
            robot.place_at(x + (col - 0.5) * dx, y + (row - (rows - 1) / 2) * dy)
        else:
            robot.place_on(bowl)
