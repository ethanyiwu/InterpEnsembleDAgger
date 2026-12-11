def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    hx = max(o.size[0] for o in blocks) / 2
    hy = max(o.size[1] for o in blocks) / 2
    dx, dy = hx + 0.002, hy + 0.002
    if len(blocks) == 1:
        offsets = [(0, 0)]
    elif len(blocks) == 2:
        offsets = [(0, -dy), (0, dy)]
    else:
        offsets = [(-dx, -dy), (-dx, dy), (dx, -dy), (dx, dy)]

    rx, ry = bowl.size[0] / 2, bowl.size[1] / 2
    fits = len(blocks) <= len(offsets) and all(
        ((abs(x) + hx) / rx) ** 2 + ((abs(y) + hy) / ry) ** 2 < 1
        for x, y in offsets
    )
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            x, y = offsets[i]
            robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
        else:
            robot.place_on(bowl)
