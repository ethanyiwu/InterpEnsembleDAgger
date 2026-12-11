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
    slots = {
        1: [(0, 0)],
        2: [(-.5, 0), (.5, 0)],
        3: [(-.5, -.3), (.5, -.3), (0, .7)],
        4: [(-.5, -.5), (.5, -.5), (-.5, .5), (.5, .5)],
    }.get(len(blocks), [])
    offsets = [(1.05 * dx * u, 1.05 * dy * v) for u, v in slots]
    rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
    fits = offsets and all(
        ((abs(u) + dx / 2) / rx) ** 2 + ((abs(v) + dy / 2) / ry) ** 2 < 1
        for u, v in offsets
    )

    x, y, _ = bowl.pos
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            u, v = offsets[i]
            robot.place_at(x + u, y + v)
        else:
            robot.place_on(bowl)
