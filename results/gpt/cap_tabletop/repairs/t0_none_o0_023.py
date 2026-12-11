def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    dx = max(o.size[0] for o in blocks) + 0.002
    dy = max(o.size[1] for o in blocks) + 0.002
    slots = {
        1: [(0, 0)],
        2: [(-dx / 2, 0), (dx / 2, 0)],
        3: [(-dx / 2, -dy / 3), (dx / 2, -dy / 3), (0, 2 * dy / 3)],
    }.get(len(blocks), [(x, y) for x in (-dx / 2, dx / 2)
                        for y in (-dy / 2, dy / 2)])

    bx, by, _ = bowl.pos
    width, depth, _ = bowl.size
    fits = all(((2 * abs(x) + dx) / width) ** 2
               + ((2 * abs(y) + dy) / depth) ** 2 <= 1 for x, y in slots)
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            x, y = slots[i % len(slots)]
            robot.place_at(bx + x, by + y)
        else:
            robot.place_on(bowl)
