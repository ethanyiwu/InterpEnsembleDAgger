def program(robot):
    objects = robot.objects()
    bowl = next(o for o in objects if o.category == "bowl"
                and {"gray", "grey"} & set(o.description.lower().split()))
    warm = {"red", "orange", "yellow", "pink", "brown"}
    blocks = [o for o in objects if o.category == "block"
              and warm & set(o.description.lower().split())]
    if not blocks:
        return

    x, y, _ = bowl.pos
    w = max(o.size[0] for o in blocks)
    h = max(o.size[1] for o in blocks)
    dx, dy = (w + 0.002) / 2, (h + 0.002) / 2
    slots = [(-dx, -dy), (dx, -dy), (-dx, dy), (dx, dy)]
    if len(blocks) == 2:
        slots = [(-dx, 0), (dx, 0)]
    elif len(blocks) == 3:
        slots = [(-dx, -2 * dy / 3), (dx, -2 * dy / 3), (0, 4 * dy / 3)]

    fits = len(blocks) > 1 and all(
        ((2 * abs(a) + w) / bowl.size[0]) ** 2
        + ((2 * abs(b) + h) / bowl.size[1]) ** 2 <= 1
        for a, b in slots
    )
    for i, block in enumerate(blocks):
        robot.grasp(block)
        if fits:
            a, b = slots[i % len(slots)]
            robot.place_at(x + a, y + b)
        else:
            robot.place_on(bowl)
