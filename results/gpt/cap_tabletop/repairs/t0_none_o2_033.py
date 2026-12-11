def program(robot):
    objects = robot.objects()
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    x, y, _ = bowl.pos
    cols = min(2, len(blocks))
    rows = (len(blocks) + cols - 1) // cols
    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    sx, sy = dx + 0.002, dy + 0.002
    width = dx + (cols - 1) * sx
    depth = dy + (rows - 1) * sy
    fits = (width / bowl.size[0])**2 + (depth / bowl.size[1])**2 <= 1

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            robot.place_at(x + (i % cols - (cols - 1) / 2) * sx,
                           y + (i // cols - (rows - 1) / 2) * sy)
        else:
            robot.place_on(bowl)
