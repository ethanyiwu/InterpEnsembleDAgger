def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    dx = 1.05 * max(o.size[0] for o in blocks)
    dy = 1.05 * max(o.size[1] for o in blocks)
    offsets = {
        1: [(0, 0)],
        2: [(-dx / 2, 0), (dx / 2, 0)],
        3: [(-dx / 3, -dy / 2), (-dx / 3, dy / 2), (2 * dx / 3, 0)],
        4: [(x, y) for x in (-dx / 2, dx / 2) for y in (-dy / 2, dy / 2)],
    }.get(len(blocks), [])
    fits = bool(offsets) and all(
        ((2 * abs(x) + block.size[0]) / bowl.size[0]) ** 2
        + ((2 * abs(y) + block.size[1]) / bowl.size[1]) ** 2 <= 1
        for block, (x, y) in zip(blocks, offsets)
    )

    bx, by, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            x, y = offsets[i]
            robot.place_at(bx + x, by + y)
        else:
            robot.place_on(bowl)
