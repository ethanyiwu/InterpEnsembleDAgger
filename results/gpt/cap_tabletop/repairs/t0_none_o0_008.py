def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    dx = max(o.size[0] for o in blocks)
    dy = max(o.size[1] for o in blocks)
    offsets = {
        2: [(-0.5, 0), (0.5, 0)],
        3: [(-0.5, -1/3), (0.5, -1/3), (0, 2/3)],
        4: [(-0.5, -0.5), (0.5, -0.5), (-0.5, 0.5), (0.5, 0.5)],
    }.get(len(blocks), [])
    slots = [(x * (dx + 0.002), y * (dy + 0.002)) for x, y in offsets]
    fits = slots and all(
        ((2 * abs(x) + dx) / bowl.size[0]) ** 2
        + ((2 * abs(y) + dy) / bowl.size[1]) ** 2 <= 1
        for x, y in slots
    )

    bx, by, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            x, y = slots[i]
            robot.place_at(bx + x, by + y)
        else:
            robot.place_on(bowl)
