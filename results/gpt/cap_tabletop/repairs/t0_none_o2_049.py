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
    dx, dy = hx + 0.001, hy + 0.001
    slots = {
        2: [(-dx, 0), (dx, 0)],
        3: [(-2 * dx / 3, -dy), (-2 * dx / 3, dy), (4 * dx / 3, 0)],
        4: [(x, y) for x in (-dx, dx) for y in (-dy, dy)],
    }.get(len(blocks), [])
    if any(((abs(x) + hx) / (bowl.size[0] / 2)) ** 2
           + ((abs(y) + hy) / (bowl.size[1] / 2)) ** 2 > 0.95 ** 2
           for x, y in slots):
        slots = []

    for i, block in enumerate(blocks):
        robot.grasp(block)
        if slots:
            x, y = slots[i]
            robot.place_at(bowl.pos[0] + x, bowl.pos[1] + y)
        else:
            robot.place_on(bowl)
