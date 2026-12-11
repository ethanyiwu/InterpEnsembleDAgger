def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    layouts = {
        1: [(0, 0)],
        2: [(-1, 0), (1, 0)],
        3: [(-1, -0.75), (1, -0.75), (0, 1.25)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
    }
    dx = 0.525 * max(o.size[0] for o in blocks)
    dy = 0.525 * max(o.size[1] for o in blocks)
    x, y, _ = bowl.pos
    slots = layouts.get(len(blocks), [])
    fits = slots and all(
        ((2 * abs(i * dx) + o.size[0]) / bowl.size[0]) ** 2
        + ((2 * abs(j * dy) + o.size[1]) / bowl.size[1]) ** 2 <= 1
        for o, (i, j) in zip(blocks, slots)
    )
    for k, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            i, j = slots[k]
            robot.place_at(x + i * dx, y + j * dy)
        else:
            robot.place_on(bowl)
