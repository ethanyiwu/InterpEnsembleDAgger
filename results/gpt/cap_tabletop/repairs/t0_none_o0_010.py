def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    dx = max(o.size[0] for o in blocks) + 0.001
    dy = max(o.size[1] for o in blocks) + 0.001
    offsets = {
        2: [(-dx / 2, 0), (dx / 2, 0)],
        3: [(-dx / 2, dy / 3), (dx / 2, dy / 3), (0, -2 * dy / 3)],
    }.get(len(blocks), [])
    bx, by, _ = bowl.size
    if any(((2 * abs(x) + dx) / bx) ** 2 + ((2 * abs(y) + dy) / by) ** 2 > 1
           for x, y in offsets):
        offsets = []

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offsets:
            x, y = offsets[i]
            robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
        else:
            robot.place_on(bowl)
