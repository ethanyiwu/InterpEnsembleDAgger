def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"}.intersection(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm.intersection(o.description.lower().split())]
    if not blocks:
        return

    offsets = {
        1: [(0, 0)],
        2: [(-1, 0), (1, 0)],
        3: [(-1, -2/3), (1, -2/3), (0, 4/3)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
    }.get(len(blocks))
    dx = max(o.size[0] for o in blocks) / 2 + 0.001
    dy = max(o.size[1] for o in blocks) / 2 + 0.001
    x, y, _ = bowl.pos

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if offsets:
            u, v = offsets[i]
            robot.place_at(x + u * dx, y + v * dy)
        else:
            robot.place_on(bowl)
